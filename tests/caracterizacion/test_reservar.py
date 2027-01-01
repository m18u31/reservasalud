from datetime import datetime, timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


def test_cardiologia_dura_45_minutos(cliente):
    inicio = dia_laborable(hora=9)
    r = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )

    assert r.status_code == 201
    assert r.json()["fin"] == inicio.replace(minute=45).isoformat()
    assert r.json()["profesional"] == "Dra. Lucía Ferrer"


@pytest.mark.parametrize(
    ("cambios", "detalle"),
    [
        ({"especialidad": "traumatologia"}, "Especialidad desconocida"),
        ({"paciente": ""}, "Faltan datos del paciente"),
        ({"telefono": "123"}, "Teléfono no válido"),
        ({"telefono": "699-999-999"}, "Teléfono no válido"),
        ({"inicio": "una_fecha cualqueiera"}, "Fecha no válida"),
        (
            {"inicio": (datetime.now() - timedelta(days=1)).isoformat()},
            "No se puede reservar en el pasado",
        ),
    ],
)
# Se prueba que los datos no válidos devuelven 422 y no se envía SMS.
def test_datos_no_validos_devuelven_422_sin_sms(cliente, buzon_sms, cambios, detalle):
    r = cliente.post("/citas", json=solicitud(**cambios))
    assert r.status_code == 422
    assert r.json() == {"detail": detalle}
    assert buzon_sms.mensajes() == []


# Se prueba que si se reserva a la misma hora, se asigna el siguiente profesional disponible.
def test_misma_hora_asigna_siguiente_profesional(cliente):
    datos = solicitud(inicio=dia_laborable(hora=10).isoformat())
    primera = cliente.post("/citas", json=datos)
    segunda = cliente.post("/citas", json=datos)

    assert primera.status_code == 201
    assert segunda.status_code == 201
    assert primera.json()["profesional"] == "Dr. Pablo Santos"
    assert segunda.json()["profesional"] == "Dra. Elena Vidal"


# Se prueba que si se intenta reservar una tercera cita a la misma hora,
#  se devuelve 409 y no se envía SMS.
def test_tercera_reserva_dermatologia_devuelve_409(cliente):
    datos = solicitud(inicio=dia_laborable(hora=10).isoformat())
    for _ in range(2):
        assert cliente.post("/citas", json=datos).status_code == 201

    tercera = cliente.post("/citas", json=datos)

    assert tercera.status_code == 409
    assert tercera.json() == {"detail": "No hay profesionales libres"}


# Se prueba que si se reserva con espacios en el teléfono, se normaliza correctamente en el SMS.
def test_telefono_con_espacios_se_normaliza_en_sms(cliente, buzon_sms):
    datos = solicitud(telefono="+34 600 111 222")
    respuesta = cliente.post("/citas", json=datos)

    assert respuesta.status_code == 201
    sms = buzon_sms.mensajes()
    assert len(sms) == 1
    assert sms[0]["para"] == "34600111222@sms.reservasalud.test"


# Se prueba que el texto del SMS de confirmación es exactamente el esperado,
#  incluyendo la referencia de la cita.
def test_texto_exacto_del_sms_de_confirmacion(cliente, buzon_sms):
    inicio = dia_laborable(hora=10, minuto=15)
    respuesta = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    assert respuesta.status_code == 201
    sms = buzon_sms.mensajes()
    assert len(sms) == 1
    assert sms[0]["texto"] == (
        f"ReservaSalud: cita de dermatologia el {inicio:%d/%m/%Y} "
        f"a las 10:15 con Dr. Pablo Santos. Ref. {respuesta.json()['id']}"
    )


# Se prueba que si se reservan dos citas de cardiología a las 10:00 y 10:15,
# se asigna el mismo profesional a ambas.
def test_cardiologia_a_las_1000_y_1015(cliente):
    inicio = dia_laborable(hora=10)
    siguiente = inicio + timedelta(minutes=15)
    primera = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )
    segunda = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=siguiente.isoformat())
    )

    assert primera.status_code == 201
    assert segunda.status_code == 201
    assert primera.json()["profesional"] == "Dra. Lucía Ferrer"
    assert segunda.json()["profesional"] == "Dra. Lucía Ferrer"
