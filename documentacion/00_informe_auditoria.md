![HealthData Intelligence](../assets/marca/logotipo.png)

# Informe de auditoría previa a la implementación

**Proyecto:** HealthData Intelligence (con HealthData Academy y HealthData Patient)
**Fecha:** 1 de diciembre de 2026
**Versión del documento:** 1.0
**Estado:** borrador para revisión del promotor

---

## 1. Resumen ejecutivo

Se han auditado **cinco documentos de planificación** (plan de ejecución, datos simulados, formación de usuarios, Portal del Paciente y organización de departamentos CIE-10-ES 2026) y **16 archivos ZIP** de material de estudio (238 archivos, 1,16 GB, 7.521 páginas de PDF y unas 450.000 palabras en documentos Word).

**Veredicto:** el proyecto está en condiciones de iniciar la **Fase 0 (análisis y modelo de datos)**. **No está listo todavía para la Fase 1 (infraestructura)**: hay ocho decisiones bloqueantes (sección 6), de las cuales las tres más críticas son la disponibilidad de Oracle, los derechos de uso del material formativo y la ausencia de dos fuentes técnicas que el plan cita como base.

| Área | Estado | Resumen |
|---|---|---|
| Biblioteca de conocimiento | 🟡 Utilizable con depuración | Muy buena cobertura de codificación, documentación, gestión de pacientes y estadística. Hay inconsistencia de edición CIE, duplicados, huecos y una asignatura vacía. |
| Planificación | 🟠 Incompleta | Cuatro documentos con calendarios y alcances no consolidados; faltan módulos de admisión/episodios/citas en el backlog. |
| Catálogo de departamentos | 🟡 Sólido con correcciones | Los 22 capítulos coinciden con el Tomo I oficial. Hay incoherencias internas menores. |
| Seguridad y datos personales | 🟢 Sin hallazgos graves en el material | No se detectaron datos de pacientes. El riesgo aparece con DB2 y el Portal del Paciente, no con la biblioteca. |
| Brechas de contenido | 🔴 Relevantes | No hay material técnico de Oracle, APEX, PL/SQL, DB2, FastAPI ni RAG, y el plan de Academy prevé ejercicios de SQL y PL/SQL. |

---

## 2. Alcance y método

**Qué se revisó**

1. Los cinco documentos de planificación aportados.
2. El contenido de los 16 ZIP, sin descomprimir en el proyecto: listado, tamaño, páginas, capa de texto, palabras, duplicados por hash, ediciones de clasificación citadas y búsqueda de datos personales mediante expresiones regulares.
3. Contraste de la estructura de capítulos del documento de departamentos con el Tomo I oficial CIE-10-ES 2026 incluido en el material.

**Limitaciones que conviene conocer**

- No se leyeron las 7.521 páginas. La relación entre material y módulo se ha hecho **por título y por muestreo de contenido**, no por lectura exhaustiva.
- **No se ha verificado ningún código CIE** contra eCIEMaps ni contra las tablas oficiales. No había acceso a esas fuentes desde el entorno de trabajo.
- El escaneo de datos personales es automático y por patrones. No sustituye una revisión humana.
- Las referencias normativas (RGPD, LOPDGDD, Ley 41/2002, ENS, WCAG 2.2) proceden de los propios documentos. Deben confirmarse con el delegado de protección de datos y asesoría jurídica.
- El inventario completo está en `01_inventario_biblioteca_conocimiento.csv`.

---

## 3. Inventario de la biblioteca de conocimiento

| Asignatura | Archivos | Volumen | Módulo HDI al que alimenta | Prioridad |
|---|---:|---|---|---|
| Sistemas de información y clasificación sanitarios | 12 | 2.597 págs (incluye Tomo I: 1.600 y Tomo II: 743) | CIE-10-ES: catálogo y reglas | P0/P1 |
| Archivo y documentación sanitarios | 17 | 760 págs | Gestión documental | P0 |
| Codificación sanitaria (temario + apuntes + bancos) | 28 | 398 págs + ~276.000 palabras | CIE-10-ES | P1 |
| Extracción de diagnósticos y procedimientos | 18 | 539 págs | CIE-10-ES | P1 |
| Gestión de pacientes | 13 | 360 págs | Admisión, episodios, camas, citas (módulo nuevo) | P1 |
| Gestión administrativa sanitaria | 16 | 237 págs + audio, imágenes y casos | Expedientes | P1 |
| Validación y explotación de datos (temario + apuntes) | 19 | 229 págs + ~136.000 palabras | Indicadores y cuadros de mando | P2 |
| Terminología clínica y patología | 40 | 897 págs + 9 vídeos | Wiki (glosario) y Academy | P2 |
| Guías de estudio final | 2 | ~35.000 palabras | Academy (repaso) | P2 |
| Digitalización aplicada a los sectores productivos | 25 | 302 págs | Contexto IA, nube, transformación | P3 |
| Empleabilidad I (emergencias y soporte vital) | 16 | 443 págs | Academy opcional, urgencias | P3 |
| Empleabilidad II | 14 | 544 págs | Fuera del producto | — |
| Sostenibilidad aplicada al sistema productivo | 18 | 215 págs | Fuera del producto | — |
| Ampliación de ofimática y procesos de la información | 0 | **carpeta vacía** | — | — |

**Lectura rápida:** cerca de 3.100 páginas (P0) y 1.800 páginas más ~280.000 palabras (P1) alimentan directamente el MVP. Unas 760 páginas (Empleabilidad II y Sostenibilidad) no tienen relación con el producto y no deberían entrar en la base de conocimiento.

---

## 4. Hallazgos

Severidad: **Alta** = bloquea o puede producir un error de fondo; **Media** = degrada calidad o genera retrabajo; **Baja** = limpieza.

### 4.1 Biblioteca de conocimiento

| ID | Sev. | Hallazgo | Evidencia | Acción recomendada |
|---|---|---|---|---|
| B-01 | Alta | **La edición de la clasificación no es coherente en el material.** | Los Tomos oficiales son la 6.ª edición, enero 2026. Tres documentos del temario citan la 5.ª edición. El solucionario revisado declara haberse basado en CIE-10-CM/PCS y «edición 2024» sin consultar eCIEMaps. `SESION_3.docx` cita CIE-10-CM 15 veces. | Añadir `version_clasificacion` a cada contenido. No usar solucionarios como referencia de verdad hasta revalidarlos contra 2026. |
| B-02 | Alta | **Derechos de uso sin confirmar.** | Los códigos de archivo (UAX225, UAX227, UAX228…) y los correos de docentes indican material formativo de terceros. Hay además apuntes y bancos de preguntas elaborados por alumnos. | Confirmar licencia antes de usar este material en Academy, en el RAG o en una demostración a terceros. Para un producto distribuible, redactar contenido propio y usar el material solo como fuente de consulta interna. |
| B-03 | Media | **Los Tomos I y II no deben usarse como fuente para poblar el catálogo.** | Son PDF de 1.600 y 743 páginas con maquetación a dos columnas. Las páginas preliminares salen con la fuente corrupta (por ejemplo, el título aparece como «,1)250$&,Ï1»). En el índice aparece un número de página con el carácter «ϴ». La página 20 del Tomo II está en blanco. | Importar los ficheros de referencia oficiales del Ministerio (los que cita el documento de departamentos) y usar los PDF solo como consulta humana. |
| B-04 | Media | **Asignatura vacía.** | `Ampliación de ofimática y procesos de la información`: el ZIP pesa 366 bytes y contiene únicamente una carpeta. | Pedir el contenido o retirarla del alcance. |
| B-05 | Media | **Huecos de numeración.** | Empleabilidad I no tiene UF8 ni UF10. Empleabilidad II tiene presentaciones de UD 1, 2, 4, 5 y 6 (falta UD 3). Los apuntes de Validación cubren UF1–UF4 pero no UF5 (identificación) ni UF6 (calidad), que sí tienen PDF. | Confirmar si faltan o no existen. En Validación, completar apuntes de UF5–UF6 si se quiere cubrir calidad del dato. |
| B-06 | Media | **Un archivo mal nombrado o subido por error.** | `Cuadro Comparativo venas y arterias.pdf` y `Fases de la diastole.pdf` tienen hash idéntico. | Localizar el original del que corresponda y reemplazarlo. |
| B-07 | Baja | **Duplicados exactos (7 archivos).** | «Material de apoyo – Ud. 6 – Índices.pdf» ×3; `apuntes_estadistica_por-sesiones` ×2; el caso de B-06. | Conservar una copia canónica y registrar las demás como alias. |
| B-08 | Baja | **Varias versiones de los mismos apuntes sin canónica declarada.** | `sesion4.docx` y `sesion4_corregido.docx`; varias versiones de apuntes de estadística («nuevo-estilo», «por sesiones», «s0-s2», «s0-s3»); `APUNTES_UNIFICADOS_UF1-UF4.docx`. | Designar una versión canónica por tema y marcar las demás como obsoletas. |
| B-09 | Media | **Contenido que no es texto.** | 9 vídeos MP4, 2 audios M4A, 4 imágenes, y 13 PDF cuya página central tiene muy poco texto (diapositivas y esquemas). | Transcribir audio y vídeo antes de indexar. Para los PDF visuales, comprobar qué se pierde al extraer solo el texto. |
| B-10 | Baja | **Nombres de archivo no portables.** | Emojis, `(1)`, caracteres acentuados mal codificados en los ZIP, nombres muy largos. | Asignar un ID estable (`BIB-001`…) y un nombre normalizado. Conservar el nombre original como metadato. |
| B-11 | Baja | **Datos personales: sin hallazgos graves.** | Solo correos de docentes (aparecen en 29 archivos) y números de ejemplo (900 202 202, 999 999 999, un DNI de ejemplo en «Recursos del centro sanitario»). No se detectaron nombres de pacientes ni números de historia. | Excluir los correos de docentes del índice y de las respuestas del RAG. |

### 4.2 Planificación

| ID | Sev. | Hallazgo | Evidencia | Acción recomendada |
|---|---|---|---|---|
| P-01 | Alta | **Fuentes citadas que no están disponibles.** | El plan cita `AI Data Intelligence Platform(1).txt` y `NexoTAD_.txt` como base técnica reutilizable. Ninguno de los dos está entre los archivos aportados. El propio documento admite que no hay una aplicación HealthData ya implementada. | Aportar ambos archivos o retirar las referencias. Hasta entonces, no basar ninguna decisión técnica en ellos. |
| P-02 | Alta | **No existe un plan consolidado.** | El plan principal prevé 24 semanas. Datos simulados añade 8 semanas «que pueden solaparse». Formación añade otras 8. Portal del Paciente define cuatro fases sin duración. No hay equipo, coste ni hitos de decisión. | Construir un único calendario con dependencias y solapes explícitos (propuesta en sección 7). |
| P-03 | Alta | **Faltan módulos de gestión asistencial en el backlog P0–P3.** | El documento de departamentos define `HDI_EPISODIOS` y `HDI_CONSULTAS`, y el Portal del Paciente depende de citas y episodios. El temario de «Gestión de pacientes» cubre recursos, camas, ingresos y altas, derivaciones, transporte sanitario y citación. El plan principal no tiene módulo de admisión, episodios ni citas. | Añadir un módulo «Admisión y episodios» como P1, anterior a Indicadores y a CIE-10-ES aplicado. |
| P-04 | Alta | **El Portal del Paciente excede el alcance de una v1.0 y depende de factores externos.** | Requiere Cl@ve o certificado, representación de menores y personas con apoyos, integración con sistemas de citas y laboratorio (HL7 FHIR), EIPD y encaje con la Ley 41/2002. Su «Fase 1» ya incluye consulta de informes con autenticación reforzada, lo que contradice el MVP de cuatro pilares del plan principal. | Mantenerlo fuera de la v1.0. Reservar solo el diseño del modelo de datos y la separación de interfaces. Recuperarlo como v1.5 o v2.0 tras resolver los requisitos legales. |
| P-05 | Media | **Colisiones de nombres en el modelo de datos.** | `HDI_CONSULTAS` (agendas asistenciales) frente a `HDI_CONSULTAS_PACIENTE` (solicitudes del portal). `HDI_PACIENTES` se define con tres redacciones distintas en tres documentos. Los esquemas `HDI_PROD`, `HDI_DEMO`, `HDI_TRAINING` comparten el prefijo `HDI_` con las tablas. | Redactar una convención de nombres única y un diccionario de datos antes de crear tablas. |
| P-06 | Media | **Decisiones técnicas diferidas sin responsable.** | Edición y licencia de Oracle, versión de APEX/ORDS, Oracle AI Vector Search frente a almacén vectorial, método de conexión a DB2, hardware para OCR y modelos locales. | Cerrar en Fase 0 con responsable y fecha (sección 6). |
| P-07 | Media | **Restos de generación automática en los documentos.** | Imágenes enlazadas desde un servicio externo, marcadores «image» con favicons, parámetros `utm_source=chatgpt.com` en enlaces oficiales, y un párrafo conversacional («Una precisión sobre la documentación…») dentro del plan principal. | Limpiar antes de publicar como documentación oficial. Los enlaces a imágenes externas pueden caducar y tienen licencia desconocida. |
| P-08 | Media | **Indicadores de éxito sin línea base ni objetivo.** | La sección 8 del plan principal solo enuncia magnitudes («reducción del tiempo de búsqueda…»). Academy sí define umbrales (80 % y 100 % en controles críticos). | Fijar línea base y objetivo medibles durante la Fase 0. |

### 4.3 Catálogo de departamentos

La estructura en dos niveles (Atención Primaria y Atención Especializada) y la regla de no mezclar organización con clasificación son correctas. **Los 22 capítulos coinciden con el índice del Tomo I oficial CIE-10-ES 2026.** Se detectan estas incoherencias internas:

| ID | Sev. | Hallazgo | Acción |
|---|---|---|---|
| C-01 | Media | La tabla de correspondencia cita departamentos que no existen en las listas: **Pediatría hospitalaria, Neonatología, Angiología y Cirugía Vascular y Toxicología**. | Crearlos en el catálogo o cambiar la tabla. |
| C-02 | Baja | **Nutrición Clínica** aparece dentro de «Endocrinología y Nutrición» (2.1) y también en «Terapéuticas y de soporte» (2.4). | Decidir si es servicio propio o subunidad. |
| C-03 | Baja | La numeración «1. Atención Primaria» está duplicada. Obstetricia figura entre las quirúrgicas y Ginecología aparte. | Corregir numeración y confirmar el criterio de agrupación con un clínico. |
| C-04 | Baja | Los títulos de capítulo están abreviados. El capítulo 5 oficial es «Trastornos Mentales, del Comportamiento y del Desarrollo Neurológico». | Usar los títulos oficiales exactos en `HDI_CIE10_*`. |
| C-05 | Media | La lista de especialidades no se apoya en un catálogo oficial. | Contrastarla con el listado oficial de especialidades en Ciencias de la Salud (RD 183/2008) y con el catálogo de unidades asistenciales aplicable. *Verificar la norma vigente antes de adoptarla.* |
| C-06 | Media | Se propone CIAP-2 para Atención Primaria. El temario trata CIAP-2 (14 menciones en «Sistemas de información y clasificación», UF2), pero **no se aporta ninguna tabla de correspondencia CIAP-2 ↔ CIE-10-ES**. | Obtener la tabla oficial y añadir `HDI_CIAP2`. |

### 4.4 Seguridad, datos y cumplimiento

| ID | Sev. | Hallazgo | Acción recomendada |
|---|---|---|---|
| S-01 | Alta | La biblioteca no contiene datos clínicos reales, pero **la integración con DB2 y el Portal del Paciente sí los tratarán**. No hay aún responsable del tratamiento ni DPD identificados en el proyecto. | No conectar DB2 ni cargar datos reales hasta tener EIPD, base jurídica y entorno separado. Hasta entonces, trabajar solo con datos ficticios. |
| S-02 | Media | El asistente IA y el RAG dependen de documentación con derechos sin aclarar (B-02) y de hardware para modelos locales sin definir. | Decidir hardware y política de modelos en la Fase 0. |
| S-03 | Media | El plan propone que la IA proponga códigos. | Mantener como regla de diseño que ningún código es definitivo sin validación profesional. Valorar con asesoría jurídica si la funcionalidad requiere evaluación bajo el marco europeo de IA o de productos sanitarios. |

---

## 5. Cobertura del material por módulo

La cobertura se ha estimado por título y muestreo.

| Módulo / capacidad | Material disponible | Cobertura | Brecha |
|---|---|---|---|
| Catálogo CIE-10-ES diagnósticos y procedimientos | Tomos I y II (6.ª ed. 2026), UAX225 UF1–UF8, Sistemas UF2–UF9, Extracción UF1–UF8 | 🟢 Alta | Importar tablas oficiales. Resolver B-01. |
| Gestión documental sanitaria | Archivo y documentación UF1–UF6 + DS Unidades 1–6 | 🟢 Alta | — |
| Admisión, episodios, camas y citas | Gestión de pacientes UF1–UF6 | 🟢 Alta | Módulo ausente en el backlog (P-03). |
| Expedientes administrativos | Gestión administrativa UF1–UF5 y casos prácticos con soluciones | 🟡 Media | El temario trata gestión de tareas, proyectos y documentación; no flujos de expediente de un centro concreto. |
| Indicadores y cuadros de mando | Validación y explotación UF1–UF6, cuadernos y solución en Excel | 🟢 Alta | Apuntes de UF5–UF6 pendientes. |
| Glosario clínico y terminología | Terminología clínica UF1–UF6 | 🟢 Alta | Vídeos sin transcribir. |
| Interoperabilidad (HL7, DICOM, SNOMED) | Menciones en Sistemas UF1 y Terminología UF1 | 🟠 Baja | Solo conceptual. No hay material técnico FHIR ni HL7 v2. |
| Oracle, APEX, PL/SQL, ORDS, DB2 | **Ninguno** (la asignatura de ofimática está vacía) | 🔴 Nula | Los ejercicios de SQL y PL/SQL de Academy no tienen fuente. |
| Python, FastAPI, OCR, LLM, RAG | Solo conceptos de IA en Digitalización UF7 | 🔴 Casi nula | Todo el contenido técnico habrá que elaborarlo. |
| Seguridad y protección de datos | No identificado como asignatura propia | 🟠 Por verificar | Revisar si Archivo y documentación UF4–UF5 trata confidencialidad y normativa. |
| Urgencias y soporte vital | Empleabilidad I | 🟡 Media | Útil para contenidos de urgencias extrahospitalarias; no es prioritario. |

---

## 6. Decisiones bloqueantes antes de la Fase 1

| # | Decisión | Por qué bloquea | Responsable propuesto |
|---|---|---|---|
| D-01 | Edición y licencia de Oracle Database, versión de APEX/ORDS y soporte de búsqueda vectorial | Determina arquitectura, coste y entorno de desarrollo | Promotor / técnico |
| D-02 | Derechos de uso del material UAX y de los apuntes | Condiciona Academy, RAG y cualquier demostración externa | Promotor / asesoría jurídica |
| D-03 | Aportar o retirar `AI Data Intelligence Platform` y `NexoTAD` | El plan los cita como base técnica | Promotor |
| D-04 | Confirmar el alcance de la v1.0 (con Portal del Paciente fuera) y el solape de Demo y Academy | Fija calendario y equipo | Promotor |
| D-05 | Fuente y política de versiones de los catálogos CIE-10-ES (descarga oficial, adendas) | Evita mezclar ediciones | Responsable de codificación |
| D-06 | Convención de nombres, esquemas y diccionario de datos | Evita colisiones antes de crear tablas | Arquitecto de datos |
| D-07 | Hardware y política de modelos de IA local | Condiciona OCR, RAG y rendimiento | Técnico |
| D-08 | Responsable del tratamiento, DPD y calendario de la EIPD | Imprescindible antes de datos reales | Dirección / DPD |

---

## 7. Plan de arranque recomendado

**Principio:** primero una base verificable, después los datos, después la inteligencia.

**Sprint 0 · Depuración y decisiones (semanas 1–2)**

1. Cerrar D-01 a D-08 o asignarles fecha.
2. Depurar la biblioteca: resolver B-04 a B-10 y fijar versiones canónicas.
3. Aprobar la convención de nombres y el diccionario de datos (P-05, D-06).
4. Limpiar los documentos de planificación (P-07) y unificarlos en un único documento maestro con calendario.
5. Añadir el módulo «Admisión y episodios» al backlog (P-03).

**Sprint 1 · Núcleo de datos (semanas 3–5)**

1. Esquema del catálogo maestro de organización (`niveles`, `centros`, `departamentos`, `especialidades`, `unidades`).
2. Importación de CIE-10-ES 2026 desde tablas oficiales, con campo de versión.
3. Usuarios, roles y auditoría.
4. Generador de datos ficticios (reproducible, con semilla fija).

**A partir de la semana 6**, en paralelo: gestión documental, admisión y episodios, expedientes. El gestor de conocimiento y la wiki se alimentan desde el Sprint 1.

**Propuesta de secuencia de calendario** (a validar con el equipo real):

| Bloque | Cuándo | Observación |
|---|---|---|
| Plan principal (Fases 0–6) | Semanas 1–24 | Se mantiene el calendario original tras añadir admisión y episodios, lo cual probablemente exige ampliarlo. |
| Datos simulados y entorno de prácticas | Desde la semana 3, solapado | Los datos deben existir antes que los módulos que los consumen. |
| Academy | Desde la semana 6 | Primero manual de usuario y simulador administrativo. El contenido técnico de Oracle y RAG depende de material aún inexistente. |
| Portal del Paciente | Después de la v1.0 | Sujeto a D-08 y a los requisitos legales. |

---

## 8. Gestor de conocimiento, wiki y plataforma de formación

El material se convertirá en un **servicio de conocimiento común** para tres usos: guiar el desarrollo, alimentar una wiki de consulta y nutrir HealthData Academy.

### 8.1 Flujo de ingestión

```
Recibido → Normalizado → Extraído → Catalogado → Validado → Publicado
 (ZIP)     (ID y nombre)  (texto o    (metadatos)  (revisor)   (Wiki / Academy / RAG)
                          transcripción)
```

Solo el contenido en estado **Validado** puede publicarse en la wiki, usarse en ejercicios o servirse al RAG.

### 8.2 Metadatos mínimos por documento

`id`, `asignatura`, `unidad`, `tipo`, `idioma`, `clasificacion_y_version` (por ejemplo, CIE-10-ES 6.ª ed. 2026), `licencia`, `estado_validacion`, `version_canonica`, `modulo_hdi`, `propietario`, `fecha_revision`.

### 8.3 Reglas del gestor

1. Todo contenido de codificación lleva **versión de clasificación obligatoria**.
2. El RAG responde siempre **con cita al documento y a la unidad** de origen.
3. Los solucionarios sin validar nunca se muestran como respuesta correcta.
4. Los correos y datos de contacto de personas se excluyen del índice.
5. El material con licencia no aclarada queda en estado «solo consulta interna».

### 8.4 Wiki de consultas (estructura inicial)

Glosario clínico · Codificación CIE-10-ES · Gestión documental · Admisión y gestión de pacientes · Expedientes · Estadística e indicadores · Organización sanitaria · Preguntas frecuentes del sistema.

### 8.5 Correspondencia con el catálogo inicial de Academy

| Curso | Fuente disponible | Estado |
|---|---|---|
| HDA-003 Gestión documental sanitaria | Archivo y documentación | 🟢 Hay material |
| HDA-004 Expedientes y procedimientos | Gestión administrativa + Gestión de pacientes | 🟡 Parcial |
| HDA-005 Introducción a CIE-10-ES | Codificación, Extracción y Sistemas | 🟢 Hay material (sujeto a B-01) |
| HDA-006 y HDA-007 Indicadores, informes y cuadros de mando | Validación y explotación | 🟢 Hay material para conceptos, faltan casos con la herramienta real |
| HDA-008 Uso responsable del asistente IA | Digitalización UF7 (conceptual) | 🟠 Hay que redactarlo |
| HDA-001, 002, 009 y 010 | Específicos de la aplicación | 🔴 Hay que redactarlos cuando exista la aplicación |
| Ejercicios SQL, PL/SQL, RAG | Ninguno | 🔴 Hay que crearlos |

**Activos reutilizables ya existentes:** un banco de 115 preguntas de Validación (según su propia cabecera), un banco de preguntas de codificación organizado por sesiones y niveles, cuadernos de ejercicios de estadística con solución en Excel, guías de estudio final y casos prácticos con soluciones de gestión administrativa.

---

## 9. Estructura del repositorio propuesta

```
healthdata_intelligence/
├── iniciar_servidor.bat          ← lanzador del servidor simulado
├── servidor_simulado.py
├── documentacion/                ← raíz de toda la documentación
│   ├── README.md
│   ├── 00_informe_auditoria.md
│   └── 01_inventario_biblioteca_conocimiento.csv
├── database/                     (pendiente: esquema, procedimientos, datos demo)
├── backend/                      (pendiente: generadores, validadores, servicios IA)
├── biblioteca_conocimiento/      (pendiente: material normalizado y catalogado)
└── training/                     (pendiente: ejercicios, escenarios, soluciones)
```

Regla de trabajo: **toda decisión, cambio de alcance y resultado de análisis se documenta en `documentacion/`**, con número de orden y fecha.

---

## 10. Próximos pasos propuestos

1. Revisar este informe y responder a las decisiones D-01 a D-08.
2. Aportar o descartar `AI Data Intelligence Platform` y `NexoTAD`.
3. Con eso, redactar el documento maestro unificado (alcance, calendario, riesgos).
4. Producir la convención de nombres y el diccionario de datos del catálogo maestro.
5. Generar el primer lote de contenido de la wiki con el material de prioridad P0 y P1 ya depurado.

---

## 11. Seguimiento (actualización del 1 de diciembre de 2026)

| Hallazgo o decisión | Estado |
|---|---|
| P-01 / D-03: fuentes citadas y no disponibles | **Resuelto**: no se aportan; se retiran las referencias |
| P-05 / D-06: convención de nombres | **Resuelto**: aprobada |
| C-01 a C-04: correcciones del catálogo | **Aplicadas y confirmadas por el promotor** (sin revisión clínica externa) |
| B-02 / D-02: derechos del material formativo | **Atenuado**: proyecto académico con licencia educativa. Revisar si se publica fuera del centro |
| S-01 / D-08: datos reales y EIPD | **No aplica** mientras solo haya datos ficticios |
| D-01: edición de Oracle | **Abierta** |
| C-05, C-06, B-01, B-04 a B-10 | Abiertos |
