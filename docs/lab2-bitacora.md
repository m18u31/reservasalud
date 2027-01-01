# Bitácora del Lab 2 · ReservaSalud

Una entrada por sesión: qué hice, qué medí, qué me bloqueó y cómo lo resolví.
Las cifras que pide la guía se copian aquí; el anexo de evidencias las referencia.

## Sesión 1 (Partes 0 a C)

### A.7 -Política de uso de la IA
    ✎ Leed la sección 4.5. ¿Qué diferencia hay, en la nota, entre copiar una función de una IA y declararlo bien, y dejar que un agente haga vuestros commits? ¿Por qué creéis que la política distingue así los dos casos?

    Se trata de que podamos seguir el laboratorio entendiendo todos los pasos y permitir reutilizar código.  Por esos la política distingue estos dos casos. En el caso 1 no hay penalización. El caso 2 comporta una penalización de 3 puntos o el 35% (el mayor de los dos).
### B.3 - Las reglas del negocio
    Escribid las reglas de negocio que habéis encontrado en `reservar` y `cancelar`, una por línea, con el código HTTP y el mensaje que devuelve cada una. Os servirán en la Parte E.

 ### Método reservar

| Nº | Regla de negocio | Código HTTP | Mensaje |
|---|---|:---:|---|
| 1 | No se puede reservar especialidades que no tengan duración definida. | 422 | Especialidad desconocida |
| 2 | No se puede reservar cita sin validar datos de paciente. | 422 | Faltan datos del paciente |
| 3 | No se puede reservar con un número de teléfono inválido. | 422 | Teléfono no válido |
| 4 | No se puede reservar con una fecha no válida. | 422 | Fecha no valida |
| 4.a | Fecha pasada. | 422 | No se puede reservar en el pasado |
| 4.b | Fecha fin de semana. | 422 | La consulta no abre en fin de semana |
| 4.c | Formato de hora no válido. | 422 | Las citas empiezan cada 15 minutos |
| 4.d | Horario fuera de rango. | 422 | Fuera del horario de ocnsultas |
| 5 | Las citas de cardiología duran 45 minutos y las demás 30. | — | — |
| 6 | Asignación automática de profesional activo. | — | — |
| 6.a | No hay profesionales disponibles. | 409 | No hay profesionales libres |
| 7 | Notificacion por sms. | — | — |

### Método cancelar

| Nº | Regla de negocio | Código HTTP | Mensaje |
|---|---|:---:|---|
| 1 | Si no existe la cita no se cancela nada. | 404 | La cita no existe |
| 2 | Si la cita ya está cancelada no se cancela nada. | | La cita ya estaba cancelada |
| 3 | Si la cita estaba programada en el pasado no se cancela. | | La cita ya ha pasado |
| 4 | Si se pide cancelar con menos de 24h de antelación, no se cancela. | | La cita ya ha pasado |
| 5 | Notificacion por sms. | — | — |

### B.4 — Mapa de componentes

![Mapa de componentes de ReservaSalud](./mapa-componentes.png)

Salen 3 flechas rojas. Si no arrancas docker, las conexiones con PostgreSQL y Mailpit fallarán ya que los servicios no se encuentran,

### C.1 

Lines of Code 431. 296 Python, 125 Shell, 10, Docker
Maintainability rating y número de issues (Overview) A, 0
Technical Debt (Measures → Maintainability) 36 minutes
Technical Debt Ratio (Measures → Maintainability) 0,3%
Security issues y Security Hotspots (Overview) 7,0
Duplications (Overview) 0%

### C.2 
Calculando la complejidad ciclomática de forma manual me salen 13 y 5 para RecervarCita y Cancelar respectivamente.
Pondría un umbral de 10 porque es el valor por defecto de Ruff, limitaría el número de pruebas necesarias y facilitaría el mantenimiento del código. Además en cancelar tendría margen para añadir nuevas funcionalidades.

### C.3 — Hotspots y bus factor en el historial

| Archivo | Cambios (commits) | Suma de V(G) de sus funciones | Cambios × V(G) |
|---|:---:|:---:|:---:|
| `src/citas_api/servicio_citas.py` | 10 | 24 | 240 |
| `src/citas_api/main.py` | 3 | 1 | 3 |

¿Qué archivo es el hotspot y por cuánto? ¿Qué porcentaje de sus cambios hizo una sola persona y qué riesgo supone (bus factor, Tema 2, §2.2, págs. 38 y 39)? ¿Cuántos de los 15 mensajes de commit siguen Conventional Commits?

El archivo Hotspot es el servicio_citas por 7. El 80% de los cambios lo hizo una sola persona. Bus Factor = 1. Solo 4 commists siguen conventional Commits

### C.4 Ratio de deuda técnica de ReservaSalud
la calificación A no refleja el miedo del equipo porque no tiene en cuenta la complejidad ciclomática ni que el 80% de los cambios los haya hecho una sola persona. En la práctica dice que el equipo tiene mucho miedo a tocar el codigo. El cálculo seria Dt = 36/431*30 = 0,279
## Sesión 2 (Partes D a F)

## Sesión 3 (Partes G y H)

## Sesión 4 (Partes I y J)
