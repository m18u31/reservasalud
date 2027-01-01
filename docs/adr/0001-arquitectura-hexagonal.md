# ADR-NNNN: Título corto en forma de decisión

- **Estado:** Refactorizar citas-api a arquitectura hexagonal | aceptada |
- **Fecha:** 2027-01-01
- **Decisores:** Tech Lead

## Contexto

Complejidad ciclomática V(G) de la funci´pn reservar por encima del umbral definido 10. Llamadas a servicios externos implementadas en servicio_citas.py. ![Mapa de componentes de ReservaSalud](../mapa-componentes.png)

[E5 - Complejidad ciclomática, hotspots y bus factor](../evidencias/lab2/E5_20261231T154315Z.txt)

## Opciones consideradas
1. Arquitectura Hexagonal
2. Capas clásicas sin inversión de dependencias
3. No refactorizar y probar solo de extremo a extremo

## Decisión
Elegimos la opción Arquitectura Hexagonal porque además de reducir el acoplamientos podremos reducir la complejidad ciclomática.

## Consecuencias
- Positivas: Desacoplamiento y reducción de V(G) facilitando el mantenimiento futuro.
- Negativas (lo que aceptamos pagar): Mayor tiempo de desarrollo inicial, más líneas de código y mayor complejidad estructural.
- Cómo sabremos si nos equivocamos (indicador y umbral): Comlejidad ciclomática V(G) <= 10 ; Violaciones de arquitectura = 0
