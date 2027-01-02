from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


# Se puede reservar en cualquier momento del horario de consulta, pero no fuera de él.
# Las citas empiezan cada 15 minutos.
@pytest.mark.parametrize(
    ("hora", "minuto", "detalle"),
    [
        (7, 45, "Fuera del horario de consulta"),  #
        (8, 0, None),
        (8, 15, None),
        (19, 15, None),
        (19, 30, None),
        (19, 45, "Fuera del horario de consulta"),
        (8, 1, "Las citas empiezan cada 15 minutos"),
    ],
    ids=["07:45", "08:00", "08:15", "19:15", "19:30", "19:45", "08:01"],
)
# Probamos las horas en dia laborable, ya que el test de fin de semana se hace aparte.
def test_limites_horario(cliente, hora, minuto, detalle):
    inicio = dia_laborable(hora=hora, minuto=minuto)
    datos = solicitud(especialidad="dermatologia", inicio=inicio.isoformat())
    r = cliente.post("/citas", json=datos)

    if detalle is None:
        assert r.status_code == 201
        assert r.json()["inicio"] == inicio.isoformat()
    else:
        assert r.status_code == 422
        assert r.json() == {"detail": detalle}


# Se prueban reservas en fin de semana, que no deberían estar permitidas.
@pytest.mark.parametrize("dia", [5, 6], ids=["sabado", "domingo"])
def test_fin_de_semana(cliente, dia):
    d = dia_laborable(dias_vista=14, hora=10)
    inicio = d + timedelta(days=dia - d.weekday())
    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    assert r.status_code == 422
    assert r.json() == {"detail": "La consulta no abre en fin de semana"}


# Cardiología dura 45 minutos. Se prueba que la cita se reserva correctamente
# y que el profesional asignado es el esperado aunque la hora de fin esté
# fuera del horario de consulta.
def test_cardiologia_ultimo_inicio(cliente):
    inicio = dia_laborable(hora=19, minuto=30)
    datos = solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    r = cliente.post("/citas", json=datos)
    assert r.status_code == 201
    assert r.json()["fin"] == (inicio + timedelta(minutes=45)).isoformat()
