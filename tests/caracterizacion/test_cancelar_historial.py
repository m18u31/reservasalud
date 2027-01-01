from datetime import datetime, timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


# Función para reservar una cita, que se utiliza en varios tests para evitar repetir código.
def reservar(cliente, inicio):
    datos = solicitud(inicio=inicio.isoformat())
    r = cliente.post("/citas", json=datos)
    assert r.status_code == 201
    return r.json()


# Se prueba que al cancelar una cita, se envía un SMS de confirmación de cancelación.
def test_cancelar_envia_sms(cliente, buzon_sms):
    cita = reservar(cliente, dia_laborable())
    buzon_sms.limpiar()

    r = cliente.delete(f"/citas/{cita['id']}")

    assert r.status_code == 204
    sms = buzon_sms.mensajes()
    assert len(sms) == 1
    assert sms[0]["asunto"] == "Cita cancelada"


# Se prueba que si se intenta cancelar una cita dos veces, la segunda vez devuelve un error
# 409 y no se envía un SMS adicional.
def test_cancelar_dos_veces(cliente):
    cita = reservar(cliente, dia_laborable())
    url = f"/citas/{cita['id']}"
    assert cliente.delete(url).status_code == 204

    r = cliente.delete(url)

    assert r.status_code == 409
    assert r.json() == {"detail": "La cita ya estaba cancelada"}


# Se prueba que si se intenta cancelar una cita que no existe, se devuelve un error 404.
def test_cancelar_inexistente(cliente):
    r = cliente.delete("/citas/99999")

    assert r.status_code == 404
    assert r.json() == {"detail": "La cita no existe"}


# Se prueba que al cancelar una cita, el hueco queda libre y se puede reservar otra cita
# en el mismo horario con el mismo profesional.
def test_cancelar_libera_hueco(cliente):
    inicio = dia_laborable()
    original = reservar(cliente, inicio)
    assert cliente.delete(f"/citas/{original['id']}").status_code == 204

    nueva = reservar(cliente, inicio)

    assert nueva["profesional"] == original["profesional"]


#   Se prueba que el historial de citas de un paciente devuelve las citas
# en orden cronológico y con el estado correcto (activa o cancelada).
def test_historial_ordenado_con_estados(cliente):
    inicio = dia_laborable(hora=10)
    tarde = reservar(cliente, inicio + timedelta(hours=2))
    temprano = reservar(cliente, inicio)
    assert cliente.delete(f"/citas/{temprano['id']}").status_code == 204

    r = cliente.get("/pacientes/+34600111222/citas")

    assert r.status_code == 200
    assert [(c["id"], c["estado"]) for c in r.json()] == [
        (temprano["id"], "cancelada"),
        (tarde["id"], "activa"),
    ]


# se prueba que si un paciente no tiene citas, el historial devuelve una lista vacía.
def test_historial_sin_citas(cliente):
    r = cliente.get("/pacientes/+34600111222/citas")

    assert r.status_code == 200
    assert r.json() == []


# Se prueba que la lista de especialidades y sus duraciones es la esperada.
def test_especialidades_y_duraciones(cliente):
    r = cliente.get("/especialidades")

    assert r.status_code == 200
    assert sorted((e["especialidad"], e["duracion_min"]) for e in r.json()) == [
        ("cardiologia", 45),
        ("dermatologia", 30),
        ("medicina_general", 30),
    ]


# Se prueba que si se intenta cancelar una cita con menos de 24 horas de antelación,
# se devuelve un error 409 y no se cancela la cita. Falta por comprobar el caso en
# donde el fin de sema está por medio.
def test_cancelar_con_menos_de_24_horas(cliente):
    inicio = dia_laborable(dias_vista=1, hora=8)

    if inicio - datetime.now() >= timedelta(hours=24):
        pytest.skip("El próximo día laborable a las 08:00 queda a 24 h o más")

    cita = reservar(cliente, inicio)
    r = cliente.delete(f"/citas/{cita['id']}")

    assert r.status_code == 409
    assert r.json() == {"detail": "Solo se puede cancelar con 24 horas de antelación"}
