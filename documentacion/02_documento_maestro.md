![HealthData Intelligence](../assets/marca/logotipo.png)

# Documento maestro del proyecto

**Documento:** 02 · **Fecha:** 1 de diciembre de 2026 · **Versión:** 0.1 · **Estado:** borrador para aprobación

Unifica los cinco documentos de origen (plan de ejecución, datos simulados, formación, Portal del Paciente y departamentos) y aplica la auditoría (`00_informe_auditoria.md`). Donde haya diferencias, **manda este documento**.

---

## Contexto actualizado (1 dic 2026)

El proyecto se presenta como **trabajo final del ciclo de Técnico Superior en Documentación y Administración Sanitarias**, con **licencia solo educativa**. Los datos de demostración residen en un esquema **Db2** (`HDIDEMO`), simulado en este entorno (documento 04). La contratación y los precios de la página de lanzamiento son una simulación.

## 1. Productos

| Producto | Usuarios | Estado |
|---|---|---|
| **HealthData Intelligence** | Trabajadores: gestión documental, expedientes, codificación, indicadores, auditoría | Núcleo de la v1.0 |
| **HealthData Academy** | Trabajadores y formadores: cursos, prácticas, evaluación | En paralelo, con datos ficticios |
| **HealthData Patient** | Pacientes y representantes | **Fuera de la v1.0** (P-04) |

## 2. Alcance de la v1.0

**Incluido:** usuarios, roles y auditoría · gestión documental · catálogo CIE-10-ES 2026 y búsqueda · admisión y episodios · expedientes · entorno de datos ficticios · primer conjunto de cursos de Academy · wiki de consulta.

**Después del MVP:** integración con DB2 (solo lectura) · indicadores y cuadros de mando · asistente IA con RAG.

**Aplazado:** Portal del Paciente. Solo se reserva el diseño del modelo de datos y la separación de interfaces.

**Regla permanente:** la IA propone, localiza y resume; nunca decide ni asigna códigos definitivos sin validación profesional.

## 3. Backlog consolidado

| Prio. | Módulo | Depende de | Material de apoyo en la biblioteca | Estado |
|---|---|---|---|---|
| P0 | Usuarios, roles y auditoría | Decisión D-01 | Poco | Sin iniciar |
| P0 | Catálogo maestro de organización | — | Documento de departamentos | **Esquema y datos listos (sin probar en Oracle)** |
| P0 | Gestión documental | Usuarios | Archivo y documentación | Sin iniciar |
| P1 | CIE-10-ES (catálogo y búsqueda) | Tablas oficiales, D-05 | Tomos, Codificación, Extracción, Sistemas | Capítulos cargados; falta el catálogo completo |
| P1 | **Admisión y episodios** (nuevo, P-03) | Catálogo de organización | Gestión de pacientes | Sin iniciar |
| P1 | Expedientes | Usuarios, documental | Gestión administrativa | Sin iniciar |
| P1 | Datos ficticios (Demo) | Esquema | — | Sin iniciar |
| P1 | Academy (manual, incorporación, simulador administrativo) | Demo | Archivo, Gestión administrativa, Codificación | Sin iniciar |
| P2 | Integración DB2 | EIPD, D-08 | Sistemas (conceptual) | Bloqueada |
| P2 | Indicadores y cuadros de mando | Episodios, Demo | Validación y explotación | Sin iniciar |
| P3 | Asistente IA (RAG) | Biblioteca validada, D-02, D-07 | Digitalización UF7 (conceptual) | Bloqueado |

## 4. Arquitectura (resumen)

Oracle Database con PL/SQL como núcleo de datos y reglas · Oracle APEX como interfaz de gestión · ORDS para APIs REST · Python/FastAPI como capa de IA (OCR, RAG, LLM local) separada y expuesta por API · DB2 como fuente externa de solo lectura · capa transversal de seguridad (roles, mínimo privilegio, cifrado, auditoría). APEX no ejecuta modelos de IA.

Tres esquemas por entorno (`HDIPROD`, `HDIDEMO`, `HDITRAIN`), sin acceso cruzado. Convención de nombres en `03_catalogo_maestro_organizacion.md`.

## 5. Calendario propuesto

El plan original de 24 semanas **no incluye** admisión y episodios, que aún no tiene estimación. **Mientras no se estime, el calendario no es fiable.** Lo siguiente es una ordenación propuesta, no un compromiso.

| Semanas | Plan principal (original) | En paralelo |
|---|---|---|
| 1–2 | Fase 0: análisis y decisiones | Depuración de la biblioteca |
| 3–5 | Fase 1: infraestructura y base de datos | Diseño y generador de datos ficticios (desde la 3) |
| 6–9 | Fase 2: aplicación y gestión documental | Inicio de Academy: manual de usuario y cursos de incorporación (desde la 6) |
| 10–13 | Fase 3: codificación e integración | Simulador de tareas administrativas |
| 14–16 | Fase 4: indicadores y reporting | Evaluaciones y panel de seguimiento |
| 17–20 | Fase 5: inteligencia artificial | Asistente formativo (tras validar la biblioteca) |
| 21–24 | Fase 6: validación y despliegue | Piloto de Academy |
| Posterior | — | Portal del Paciente, sujeto a D-08 |

## 6. Registro de decisiones

| # | Decisión | Estado |
|---|---|---|
| D-01 | Edición y licencia de Oracle, APEX/ORDS y búsqueda vectorial | **Abierta** |
| D-02 | Derechos de uso del material UAX y apuntes | **Atenuada**: uso académico con licencia educativa. Revisar si el proyecto se publica fuera del centro |
| D-03 | Aportar o retirar `AI Data Intelligence Platform` y `NexoTAD` | **Cerrada (1 dic 2026): no se aportan; se retiran las referencias.** El proyecto no se apoya en ellos |
| D-04 | Alcance v1.0 con Portal aplazado y Demo/Academy en paralelo | **Propuesta en este documento, pendiente de aprobar** |
| D-05 | Fuente y política de versiones de catálogos CIE-10-ES | **Abierta** |
| D-06 | Convención de nombres y esquemas | **Aprobada (1 dic 2026)**: esquemas `HDIPROD`, `HDIDEMO`, `HDITRAIN`; tablas `HDI_<DOMINIO>_<ENTIDAD>` |
| D-07 | Hardware y política de IA local | **Abierta** |
| D-08 | Responsable del tratamiento, DPD y EIPD | **No aplica mientras solo haya datos ficticios** |
| D-09 | Datos demo en Db2 (solo lectura) | **Adoptada**: esquema `HDIDEMO`, simulado con SQLite hasta disponer de Db2 |

## 7. Riesgos principales

| Riesgo | Efecto | Mitigación |
|---|---|---|
| Mezclar ediciones de CIE | Codificación errónea | Versión obligatoria por contenido; tablas oficiales |
| Material con derechos sin aclarar | Bloqueo de Academy y RAG | Resolver D-02; redactar contenido propio |
| Alcance creciente (Academy, Demo, Portal) | Retraso de la v1.0 | Portal fuera; solape controlado |
| Datos reales antes de la EIPD | Incumplimiento de protección de datos | Solo datos ficticios hasta cerrar D-08 |
| Módulo de admisión sin estimar | Calendario incierto | Estimarlo en la Fase 0 |
| Esquema sin probar en Oracle | Retrabajo | Probarlo en cuanto exista instancia de desarrollo |

## 8. Trazabilidad con los documentos de origen

| Documento de origen | Qué aporta | Qué se cambia |
|---|---|---|
| Plan de ejecución | Arquitectura, módulos, fases, seguridad | Se añade admisión y episodios; se retiran las referencias a fuentes no disponibles |
| Datos simulados | Entorno Demo, generador, escenarios | Esquemas por entorno renombrados (`HDIDEMO`, `HDITRAIN`) |
| Formación de usuarios | Academy, cursos HDA-001 a 010, evaluación | Los cursos específicos de la aplicación se redactan cuando exista |
| Portal del Paciente | Diseño funcional y de seguridad | Aplazado; `HDI_CONSULTAS_PACIENTE` pasa a `HDI_POR_SOLICITUDES` |
| Departamentos CIE-10-ES | Estructura asistencial | Corregido en el documento 03 |

Los documentos de origen no están copiados en esta carpeta. Si se quiere conservarlos como referencia, hay que colocarlos en `documentacion/fuentes/`.
