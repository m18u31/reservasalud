# Plan de ACS · ReservaSalud · v0.1

<!--
Estructura de las diapositivas 3.8.3 (contenido mínimo de cada sección) y 3.8.4
(extracto del plan v3.2 de ReservaSalud) del Tema 3.
Este documento explica el QUÉ y el PORQUÉ. El CÓMO ejecutable vive en el repositorio:
.github/workflows/, .pre-commit-config.yaml, pyproject.toml, sonar-project.properties...
Cada cambio de este plan se hace por Pull Request, como el código.
-->

| Versión | Fecha | Autor | Cambios |

| 0.1 | 01/01/2027 | Miguel Ángel García | Apartado D |
|---|---|---|---|

## 1. Propósito, alcance y contexto  ·  Lab 2
<!-- Producto, usuarios, características críticas ISO/IEC 25010 y requisitos de calidad medibles. -->
citas-api es un módulo de software programado en python para la gestión de reservas de citas en reservasalud. El múdulo se comunica con un servicio PostgreSQL, un servicio SMTP, el reloj de sistema y un servicio http a través del cual recibe las consultas.

### Mapa de Componentes

![Mapa de componentes de ReservaSalud](./mapa-componentes.png)

### Linea Base

| Métrica | Línea base |
|---|---|---|
| Líneas de código (LOC) | 431 | 
| Líneas de código Python | 296 |
| Líneas de código Shell | 125 | 
| Líneas de código Docker | 10 | 
| Maintainability Rating | A | 
| Issues de mantenibilidad | 0 |
| Deuda técnica | 36 minutos | 
| Ratio de deuda técnica | 0,3 % | 
| Vulnerabilidades | 7 | 
| Security Hotspots | 0 | 
| Duplicación de código | 0 % | 
| Complejidad ciclomática de crear_tablas | 3 | 
| Complejidad ciclomática de reservar | 13 | 
| Complejidad ciclomática de cancelar | 5 | 
| Complejidad ciclomática de historial | 2 | 
| Archivo hotspot | servicio_citas.py | 
| Cambios en servicio_citas.py | 10 | 
| Suma de V(G) de servicio_citas.py | 24 | 
| Cambios × V(G) de servicio_citas.py | 240 | 
| Cambios en main.py | 3 | 
| Suma de V(G) de main.py | 1 | 
| Cambios × V(G) de main.py | 3 | 
| Concentración de cambios en un único autor | 80 % | 
| Bus factor | 1 | 
| Commits que siguen Conventional Commits | 4 de 15 | 

### Tabla de Requisitos
| ID | Característica · Subcaracterística | Requisito medible | Cómo se mide (evidencia) |
|---|---|---|---|
| RC-1 | Seguridad · Confidencialidad | 0 vulnerabilidades altas o críticas abiertas más allá del plazo de §8 | Semgrep y Trivy en G1, SonarQube Cloud en G2 |
| RC-2 | Mantenibilidad · Modularidad | 0 contratos de arquitectura rotos en main | import-linter en G0 y G1 |
| RC-3 | Mantenibilidad · Analizabilidad | Ninguna función nueva o modificada supera V(G) = 10 | Ruff C901 en G0/G1 y SonarQube en G2 |
| RC-4 | Mantenibilidad · Testabilidad | Cobertura de líneas del código nuevo ≥ 80 % en main | SonarQube Cloud en G2 (cuando el pipeline ejecute las pruebas) |
| RC-5 | Eficiencia de desempeño · Comportamiento temporal | El 95 % de las solicitudes de reserva de cita deberían tener un tiempo de respuesta inferior a 500 ms | Prometheus y Grafana. Percentil 95 (p95) < 500 ms (Lab 5) |
| RC-6 | Interacción · Protección frente a errores de usuario | 100% de respuestas 4xx/5xx con JSON y mensaje | Sin trazas ni SQL
| RC-7 | Fiabilidad · Disponibilidad | SLO de Reservar cita se medirá en lab 5 | |

## 2. Marco normativo  ·  Lab 2
<!-- RGPD (datos de salud), CRA o NIS2 (y por qué), ENS si aplica, AI Act para la IA de huecos. -->
Directiva NIS2 (Directiva UE 2022/2555) por el que se regula el cumplimineto de la Normativa Europea de Ciberseguridad
RGDP - Reglamento (UE) 2016/679 especialmente los artículos siguientes:
    Art. 5 Principios del tratamiento y minimización de datos.
    Art. 6 Licitud del tratamiento.
    Art. 9 Categorías especiales de datos, incluidos los de salud.
    Art. 25 Protección de dtaos desde el diseño y por defecto.
    Art. 32 Seguridad del tratamiento.
    Art. 33 Notificación de violaciones de seguridad.

## 3. Organización y roles  ·  Lab 2
<!-- Quién decide qué: RACI mínimo, CODEOWNERS, revisor asignado. -->
| Rol         | Nombre o usuario    |
|-------------|---------------------|
| Responsable | Miguel Ángel García |
| Aprobador   | @vgmobility         |
| Tech Lead   | Richard Aviles      |   

## 4. Objetivos de calidad (SLI, SLO y presupuesto de error)  ·  Lab 5
<!-- Se completa en el Lab 5. -->

## 5. Estándares y Definition of Done  ·  Lab 2
<!-- Estilo, revisión, documentación y criterios de aceptación de un PR. -->
### Estndares
- **Estilo de código:** convenciones de Python. Ruff.
- **Revisión:** todo cambio deberá ser revisado por otro desarrollador.
- **Documentación:** actualizar la bitácora, las evidencias, la declaración
  de uso de la IA y el README.md.

### Definition of Done

- [ ] **Conventional Commits:** seguimiento del estándar de
      [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)
      en cada commit.
- [ ] **Issue enlazado:** la PR está vinculada al issue.
- [ ] **Gates en verde:** todas las pruebas automatizadas finalizan correctamente.
- [ ] **Pruebas de caracterización:** tienen que estar en verde.
      Fijan el comportamiento actual del sistema heredado
      (necesitan PostgreSQL y Mailpit).
- [ ] **Uso responsable de la IA:** se declara todo uso en `docs/lab2-ia.md`.

### Quality Gates

| Gate | Qué comprueba | Herramientas |
|------|---------------|--------------|
| G0 | Estilo, secretos y arquitectura | Ruff, Gitleaks, import-linter |
| G1 | Build, pruebas, SAST y SCA | GitHub Actions, pytest, Semgrep, Trivy |
| G2 | Calidad del código nuevo | SonarQube Cloud |
| G3 | Aprobación de un propietario del código | CODEOWNERS y ruleset de GitHub |

### Uso responsable de la IA

El código copiado de una IA está permitido si cumple cuatro condiciones:

- Lo ejecutáis en vuestro entorno.
- Explicáis con vuestras palabras qué hace.
- Declaráis para qué lo usasteis.
- Adjuntáis en `docs/lab2-ia.md` el código y el prompt.

## 6. Estrategia de pruebas  ·  Lab 2 (inicio) y Lab 3
<!-- Pirámide, tipos de prueba, cobertura, mutación, datos y entornos. -->+
Se utilizará la pirámide clásicas con una distribución.
| Tipo de prueba | Distribución |
|---|:---:|
| Pruebas unitarias | 80 % |
| Pruebas de integración | 15 % |
| Pruebas de extremo a extremo (E2E) | 5 % |
| **Total** | **100 %** |

## 7. Quality Gates  ·  Lab 2 (G0–G3), Lab 3 (G5), Lab 4 (G4), Lab 5 (G6)
<!-- Para cada gate: criterio, umbral, acción (hard/soft), responsable y evidencia (diapositivas 3.4.2 y 3.4.3). -->

| Gate | Criterio | Umbral | Acción | Responsable | Evidencia | Estado |
|---|---|---|---|---|---|---|
| G0 | Estilo de código, secretos y arquitectura | 0 errores de estilo, 0 secretos y 0 violaciones de arquitectura | Hard | Tech Lead | `docs/evidencias/lab2/` | En implantación (Lab 2) |
| G1 | Build, pruebas, SAST y SCA | 0 errores de construcción, 0 pruebas fallidas, 0 hallazgos SAST y 0 vulnerabilidades HIGH/CRITICAL con solución disponible | Hard | Tech Lead | `docs/evidencias/lab2/` | En implantación (Lab 2) |
| G2 | Calidad del código nuevo | Issues nuevos = 0, Security Hotspots sin revisar = 0, cobertura ≥ 80 %, duplicación ≤ 3 % | Hard | Tech Lead | `docs/evidencias/lab2/` | En implantación (Lab 2) |
| G3 | Aprobación de un propietario del código | ≥ 1 aprobación de un propietario distinto del autor | Hard | Tech Lead | `docs/evidencias/lab2/` | En implantación (Lab 2) |

## 8. Seguridad y cadena de suministro  ·  Lab 2 y Lab 4
<!-- SAST, SCA, secretos y plazos de corrección por severidad. -->

### Controles de seguridad

| Control | Herramienta | Gate |
|---------|-------------|------|
| SAST | Semgrep | G1 |
| SCA | Trivy | G1 |
| Detección de secretos | Gitleaks | G0 |

### Plazos de corrección de vulnerabilidades

| Severidad | Plazo de corrección |
|-----------|---------------------|
| Crítica | 48 horas |
| Alta | 7 días |
| Media | 30 días |

### Explotación activa

| Situación | Plazo de notificación |
|-----------|-----------------------|
| Explotación activa de una vulnerabilidad | < 24 horas |

## 9. Despliegue y gestión de cambios  ·  Lab 4

## 10. Observabilidad e incidentes  ·  Lab 5

## 11. Fiabilidad y resiliencia  ·  Lab 5

## 12. Métricas e informes  ·  Lab 2 (línea base) y Lab 5
    | Métrica | Línea base (Parte C) | v1.0.0 (Parte J) |
|---|---|---|
| Líneas de código (LOC) | 431 | |
| Líneas de código Python | 296 | |
| Líneas de código Shell | 125 | |
| Líneas de código Docker | 10 | |
| Maintainability Rating | A | |
| Issues de mantenibilidad | 0 | |
| Deuda técnica | 36 minutos | |
| Ratio de deuda técnica | 0,3 % | |
| Vulnerabilidades | 7 | |
| Security Hotspots | 0 | |
| Duplicación de código | 0 % | |
| Complejidad ciclomática de crear_tablas | 3 | |
| Complejidad ciclomática de reservar | 13 | |
| Complejidad ciclomática de cancelar | 5 | |
| Complejidad ciclomática de historial | 2 | |
| Archivo hotspot | servicio_citas.py | |
| Cambios en servicio_citas.py | 10 | |
| Suma de V(G) de servicio_citas.py | 24 | |
| Cambios × V(G) de servicio_citas.py | 240 | |
| Cambios en main.py | 3 | |
| Suma de V(G) de main.py | 1 | |
| Cambios × V(G) de main.py | 3 | |
| Concentración de cambios en un único autor | 80 % | |
| Bus factor | 1 | |
| Commits que siguen Conventional Commits | 4 de 15 | |
## 13. Riesgos  ·  Lab 2
<!-- Riesgos de calidad identificados, probabilidad, impacto y mitigación. -->

| ID | Riesgo | Probabilidad | Impacto | Mitigación |
|---|---|---|---|---|
| R-01 | Pérdida de conocimiento técnico y dificultades de mantenimiento debido a un bus factor de 1. | Media | Alto | Equilibrar la carga de trabajo, cumplir las directrices de documentación, utilizar Conventional Commits y establecer revisiones obligatorias mediante PR para compartir el conocimiento del código. |
| R-02 | Elevada complejidad del código, con mayor riesgo de errores, esfuerzo de mantenimiento y necesidad de pruebas. | Alta | Medio | Establecer un umbral de complejidad ciclomática V(G) ≤ 10, controlarlo mediante Ruff (C901) y refactorizar las funciones que superen dicho umbral. |
| R-03 | Fuga de información e incumplimiento de la normativa de protección de datos. | Alta | Alto | Utilizar Semgrep, Trivy, SonarQube Cloud y Gitleaks, y establecer los plazos de corrección de vulnerabilidades definidos en el apartado 8. |

## 14. Mejora continua y revisión  ·  Lab 2
<!-- Frecuencia de revisión, quién aprueba y dónde queda el historial. -->


| Elemento | Descripción |
|---|---|
| Frecuencia de revisión | Trimestral y en cada release |
| Procedimiento | Mediante Pull Request |
| Responsable de aprobación | Tech Lead |
| Historial de revisiones | Tabla de versiones del propio `PLAN-ACS.md` |
