![HealthData Intelligence](../assets/marca/logotipo.png)

# Catálogo maestro de organización asistencial

**Documento:** 03 · **Fecha:** 1 de diciembre de 2026 · **Versión:** 0.1 · **Estado:** convención aprobada y filas de la auditoría confirmadas por el promotor (1 dic 2026)

Parte del informe «Organización de departamentos asistenciales según CIE-10-ES 2026» y aplica las correcciones de la auditoría (`00_informe_auditoria.md`, hallazgos C-01 a C-06). Los datos están en `database/demo_data/` y el esquema en `database/schema/`.

---

## 1. Principio de diseño

La especialidad representa **quién atiende** al paciente. La CIE-10-ES representa **qué enfermedad o procedimiento se registra**. Son dos catálogos separados, unidos solo por una relación **orientativa**: el departamento real de un episodio lo determina el servicio responsable, nunca el código diagnóstico.

## 2. Contenido del catálogo

| Bloque | Departamentos | Unidades |
|---|---:|---:|
| Atención Primaria | 9 | 43 |
| Atención Especializada · médicas | 17 | 96 |
| Atención Especializada · quirúrgicas | 15 | 60 |
| Atención Especializada · diagnósticas | 7 | 25 |
| Atención Especializada · terapéuticas y de soporte | 11 | 1 |
| **Total** | **59** | **225** |

Jerarquía: **nivel asistencial → departamento → unidad**. Las consultas, agendas y centros se añadirán después, sin tocar esta estructura.

## 3. Cambios respecto al documento original

| ID | Hallazgo | Resolución aplicada | Estado |
|---|---|---|---|
| C-01 | Pediatría hospitalaria, Neonatología, Angiología y Cirugía Vascular y Toxicología aparecían en la tabla CIE sin departamento | Se crea el departamento **Pediatría y Neonatología (hospitalaria)** y el departamento **Angiología y Cirugía Vascular**. Toxicología se añade como unidad *Toxicología clínica* de Urgencias Hospitalarias. Cirugía Cardiovascular conserva cirugía cardíaca y de grandes vasos; la cirugía vascular pasa a Angiología | Confirmado por el promotor |
| C-02 | Nutrición Clínica duplicada | Queda como unidad de *Endocrinología y Nutrición*. Se elimina de «terapéuticas y de soporte» | Confirmado por el promotor |
| C-03 | Numeración duplicada | Códigos únicos y jerárquicos (`AP.01`, `AE.M.02.03`) | Aplicado |
| C-04 | Títulos de capítulo abreviados | Títulos y rangos copiados del Tomo I oficial (6.ª ed., enero 2026) | Aplicado |
| C-05 | Sin base en catálogo oficial de especialidades | **No resuelto.** Contrastar con el listado oficial vigente antes de pasar de «propuesto» a «confirmado». Hasta decidirlo no se crea la tabla de especialidades | Pendiente |
| C-06 | Falta tabla CIAP-2 ↔ CIE-10-ES | **No resuelto.** Requiere obtener la correspondencia oficial | Pendiente |

### Filas añadidas por la auditoría (confirmadas)

Confirmadas por el promotor el 1 de diciembre de 2026. **No ha habido revisión clínica externa**; si el proyecto se somete a un tutor clínico, conviene anotar su visto bueno.

| Código | Tipo | Nombre | Origen |
|---|---|---|---|
| `AE.M.17` | departamento | Pediatría y Neonatología (hospitalaria) | C-01 |
| `AE.M.17.01` | unidad | Pediatría hospitalaria | C-01 |
| `AE.M.17.02` | unidad | Neonatología | C-01 |
| `AE.Q.04` | departamento | Cirugía Cardiovascular | C-01 |
| `AE.Q.04.01` | unidad | Cirugía cardíaca | C-01 |
| `AE.Q.04.02` | unidad | Cirugía de grandes vasos | C-01 |
| `AE.Q.05` | departamento | Angiología y Cirugía Vascular | C-01 |
| `AE.Q.05.01` | unidad | Cirugía vascular | C-01 |
| `AE.T.08.01` | unidad | Toxicología clínica | C-01 |

## 4. Capítulos CIE-10-ES 2026 y departamentos relacionados

Títulos y rangos verificados contra el índice y las cabeceras de capítulo del Tomo I incluido en la biblioteca. La relación con departamentos procede del documento original y es **orientativa**; todavía no distingue entre relación principal y secundaria.

| Cap. | Título oficial | Rango | Departamentos relacionados |
|---:|---|---|---|
| 1 | Ciertas Enfermedades Infecciosas y Parasitarias | `A00-B99` | Enfermedades Infecciosas; Medicina Interna; Pediatría y Neonatología (hospitalaria) |
| 2 | Neoplasias | `C00-D49` | Oncología Médica; Hematología; Cirugía General y Digestiva; Anatomía Patológica; Oncología Radioterápica |
| 3 | Enfermedades de la Sangre y Órganos Hematopoyéticos y Ciertos Trastornos que Afectan al Mecanismo Inmunológico | `D50-D89` | Hematología; Alergología e Inmunología; Medicina Interna |
| 4 | Enfermedades Endocrinas, Nutricionales y Metabólicas | `E00-E89` | Endocrinología y Nutrición; Medicina Interna |
| 5 | Trastornos Mentales, del Comportamiento y del Desarrollo Neurológico | `F01-F99` | Psiquiatría y Salud Mental |
| 6 | Enfermedades del Sistema Nervioso | `G00-G99` | Neurología; Neurocirugía; Neurofisiología Clínica |
| 7 | Enfermedades del Ojo y sus Anexos | `H00-H59` | Oftalmología |
| 8 | Enfermedades del Oído y de la Apófisis Mastoides | `H60-H95` | Otorrinolaringología |
| 9 | Enfermedades del Aparato Circulatorio | `I00-I99` | Cardiología; Cirugía Cardiovascular; Angiología y Cirugía Vascular |
| 10 | Enfermedades del Aparato Respiratorio | `J00-J99` | Neumología; Cirugía Torácica; Pediatría y Neonatología (hospitalaria) |
| 11 | Enfermedades del Aparato Digestivo | `K00-K95` | Aparato Digestivo; Cirugía General y Digestiva |
| 12 | Enfermedades de la Piel y del Tejido Subcutáneo | `L00-L99` | Dermatología; Cirugía Plástica y Reparadora |
| 13 | Enfermedades del Aparato Musculoesquelético y del Tejido Conectivo | `M00-M99` | Reumatología; Traumatología y Cirugía Ortopédica; Rehabilitación y Medicina Física |
| 14 | Enfermedades del Aparato Genitourinario | `N00-N99` | Nefrología; Urología; Ginecología |
| 15 | Embarazo, Parto y Puerperio | `O00-O9A` | Obstetricia; Ginecología |
| 16 | Ciertas Afecciones Originadas en el Período Perinatal | `P00-P96` | Pediatría y Neonatología (hospitalaria) |
| 17 | Malformaciones Congénitas, Deformidades y Anomalías Cromosómicas | `Q00-Q99` | Genética Clínica; Pediatría y Neonatología (hospitalaria); Cirugía Pediátrica |
| 18 | Síntomas, Signos y Resultados Anormales de Pruebas Complementarias, no Clasificados Bajo Otro Concepto | `R00-R99` | — |
| 19 | Lesiones Traumáticas, Envenenamientos y Otras Consecuencias de Causas Externas | `S00-T88` | Urgencias Hospitalarias; Traumatología y Cirugía Ortopédica |
| 20 | Causas Externas de Morbilidad | `V00-Y99` | Urgencias Hospitalarias; Traumatología y Cirugía Ortopédica; Medicina Preventiva |
| 21 | Factores que influyen en el Estado de Salud y Contacto con los Servicios Sanitarios | `Z00-Z99` | Medicina Preventiva |
| 22 | Códigos para Propósitos Especiales | `U00-U85` | — |

Los capítulos 18 y 22 no se asignan a departamentos concretos porque aplican de forma transversal. El 21 se relaciona con Medicina Preventiva y además aplica a Atención Primaria y a todas las especialidades.

## 5. Convención de nombres (aprobada, D-06)

**Esquemas Oracle por entorno:** `HDIPROD`, `HDIDEMO`, `HDITRAIN`. Sin guion bajo, para que no choquen con el prefijo de las tablas.

**Tablas:** `HDI_<DOMINIO>_<ENTIDAD>`, máximo 30 caracteres.

| Dominio | Uso |
|---|---|
| `ORG` | Organización: niveles, centros, departamentos, unidades, profesionales, consultas |
| `CLI` | Datos asistenciales: pacientes, episodios, diagnósticos, procedimientos |
| `COD` | Clasificaciones y catálogos oficiales (CIE-10-ES y sus versiones) |
| `DOC` | Gestión documental |
| `EXP` | Expedientes administrativos |
| `SEG` | Usuarios, roles, permisos, auditoría |
| `FOR` | Formación (Academy) |
| `POR` | Portal del paciente |
| `DEM` | Control del entorno de datos ficticios |
| `IND` | Indicadores (añadido en el documento 04) |

**Equivalencias con los nombres usados en los documentos de origen**

| Nombre original | Nombre propuesto | Observación |
|---|---|---|
| `HDI_NIVELES_ASISTENCIALES` | `HDI_ORG_NIVELES` | Creada |
| `HDI_DEPARTAMENTOS` | `HDI_ORG_DEPARTAMENTOS` | Creada |
| `HDI_UNIDADES_CLINICAS` | `HDI_ORG_UNIDADES` | Creada |
| `HDI_ESPECIALIDADES` | `HDI_ORG_ESPECIALIDADES` | **No creada**: depende de C-05 |
| `HDI_ESPECIALIDAD_CIE10` | `HDI_ORG_DEPARTAMENTO_CAPITULO` | Creada, a nivel de **capítulo**. Falta la relación a nivel de categoría |
| `HDI_CENTROS`, `HDI_CONSULTAS`, `HDI_PROFESIONALES` | `HDI_ORG_CENTROS`, `HDI_ORG_CONSULTAS`, `HDI_ORG_PROFESIONALES` | Pendientes |
| `HDI_PACIENTES`, `HDI_EPISODIOS`, `HDI_DIAGNOSTICOS`, `HDI_PROCEDIMIENTOS` | `HDI_CLI_*` | Pendientes. **Un único maestro de pacientes** (`HDI_CLI_PACIENTES`) que Academy y el portal reutilizan por referencia |
| `HDI_CIE10_DIAGNOSTICOS`, `HDI_CIE10_PROCEDIMIENTOS` | `HDI_COD_CIE10_DIAGNOSTICOS`, `HDI_COD_CIE10_PROCEDIMIENTOS` | Pendientes. Se importan de tablas oficiales |
| `HDI_CONSULTAS_PACIENTE` | `HDI_POR_SOLICITUDES` | Resuelve la colisión con `HDI_CONSULTAS` (agendas) |
| `HDI_USUARIOS_PORTAL`, `HDI_AUTORIZACIONES` | `HDI_POR_USUARIOS`, `HDI_POR_AUTORIZACIONES` | Aplazadas con el portal |
| `HDI_CURSOS`, `HDI_MATRICULAS`, `HDI_EVALUACIONES`… | `HDI_FOR_*` | Pendientes |

## 6. Diccionario de datos (tablas creadas)

| Tabla | Finalidad | Claves |
|---|---|---|
| `HDI_ORG_NIVELES` | Atención Primaria y Atención Especializada | PK `id`; único `codigo` |
| `HDI_ORG_DEPARTAMENTOS` | Departamentos con categoría, origen y estado de confirmación | FK `nivel_id`; único `codigo` |
| `HDI_ORG_UNIDADES` | Subespecialidades y unidades funcionales | FK `departamento_id`; único `codigo` |
| `HDI_COD_CLASIFICACIONES` | Clasificaciones y su edición. Evita mezclar ediciones (B-01) | Único `(codigo, edicion)` |
| `HDI_COD_CIE10_CAPITULOS` | Los 22 capítulos con título oficial y rango | FK `clasificacion_id`; único `(clasificacion_id, capitulo)` |
| `HDI_ORG_DEPARTAMENTO_CAPITULO` | Relación orientativa departamento ↔ capítulo | PK compuesta |

Valores controlados: `categoria` (primaria, medica, quirurgica, diagnostica, terapeutica_soporte), `estado` (propuesto, pendiente_confirmacion, confirmado, baja), `tipo_relacion` (principal, secundaria, orientativa).

## 7. Cómo regenerar y cargar

```
python backend/generators/catalogo_organizacion.py   # genera los CSV y comprueba integridad
python backend/generators/catalogo_a_sql.py          # genera database/schema/02_carga_catalogo.sql
```

Después, en Oracle y sobre el esquema `HDIDEMO`: ejecutar `01_organizacion.sql` y luego `02_carga_catalogo.sql`.

**Qué está comprobado y qué no.** El generador valida códigos únicos, padres existentes, 22 capítulos y que todos los departamentos citados en la relación existen. Los dos `.sql` se han analizado con un analizador sintáctico de dialecto Oracle sin errores. **No se han ejecutado en una base de datos Oracle**, así que pueden surgir ajustes (por ejemplo, de versión o de juego de caracteres).

## 8. Próximos pasos de este bloque

1. Resolver C-05: contrastar con el listado oficial vigente y decidir si hace falta `HDI_ORG_ESPECIALIDADES`.
2. Obtener las tablas oficiales de CIE-10-ES 2026 y diseñar `HDI_COD_CIE10_DIAGNOSTICOS` y `HDI_COD_CIE10_PROCEDIMIENTOS`.
3. Obtener la correspondencia CIAP-2 ↔ CIE-10-ES (C-06).
4. Ejecutar el esquema en una instancia Oracle de desarrollo cuando se resuelva D-01.
