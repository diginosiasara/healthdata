![HealthData Intelligence](../assets/marca/logotipo.png)

# Entorno demo y entrenamiento en Db2

**Documento:** 04 · **Fecha:** 1 de diciembre de 2026 · **Versión:** 0.1 · **Estado:** borrador

## 1. Qué es y qué no es

Los datos de demostración y entrenamiento viven en un esquema **`HDIDEMO` de IBM Db2**, tratado como fuente externa de **solo lectura**, tal como preveía el plan original para DB2. Todos los registros son **ficticios** y llevan la marca `ficticio = 1`.

**Importante:** en este entorno de trabajo no hay un servidor Db2. Por eso:

| Pieza | Estado |
|---|---|
| Esquema Db2 (`database/db2/01_esquema_db2.sql`) | Generado. **Sin probar en Db2** |
| Carga Db2 (`database/db2/02_carga_db2.clp`) | Generada. **Sin probar en Db2** |
| Base `database/db2_demo.sqlite` | **Simula** el Db2 con las mismas tablas y datos. Es lo que usa el servidor local |
| Datos en CSV (`database/demo_data/db2/`) | Una tabla por archivo, listos para `IMPORT` |

Cuando se tenga una instancia Db2, se ejecuta el esquema y la carga, y se sustituye la base SQLite por la conexión real.

## 2. Contenido

| Tabla | Filas | Descripción |
|---|---:|---|
| `HDI_ORG_CENTROS` | 10 | 3 hospitales y 7 centros de salud ficticios |
| `HDI_ORG_PROFESIONALES` | 40 | Profesionales ficticios con categoría y departamento |
| `HDI_ORG_CAMAS` | 60 | Camas con estado (ocupada, libre, limpieza) |
| `HDI_CLI_PACIENTES` | 500 | Identificador `PAC-DEMO-nnnnn`. Sin DNI, sin tarjeta sanitaria |
| `HDI_CLI_EPISODIOS` | 1.500 | Consultas, ingresos y urgencias, dic 2024 a nov 2026 |
| `HDI_CLI_DIAGNOSTICOS` | 1.200 | Código CIE propuesto, confianza y estado (Pendiente, Validado, Rechazado) |
| `HDI_EXP_EXPEDIENTES` | 500 | Expedientes administrativos con estado |
| `HDI_DOC_DOCUMENTOS` | 1.000 | Metadatos de documentos (tipo, estado, versión) |
| `HDI_EXP_SOLICITUDES` | 300 | Solicitudes y trámites |
| `HDI_IND_MENSUALES` | 240 | 24 meses por 10 centros |
| `HDI_FOR_USUARIOS_PRACTICAS` | 20 | 17 alumnos, 2 docentes y 1 administrador |

Coincide con los volúmenes del informe de datos simulados. Las relaciones son coherentes: cada episodio tiene paciente, centro, profesional y departamento, y el departamento es compatible con el diagnóstico. Se ha comprobado la integridad referencial.

## 3. Diagnósticos CIE-10-ES

Se usan **41 códigos**. Cada uno se **comprobó contra el Tomo I oficial** (6.ª edición, enero 2026) incluido en la biblioteca. De 45 candidatos, 1 no aparecía en el Tomo y 3 se descartaron por tener la descripción truncada en la extracción (quedan 41). Las descripciones son las del Tomo; las dos que salían cortadas se completaron a mano. Los 41 códigos son una muestra didáctica, **no el catálogo completo** (eso sigue pendiente, D-05).

## 4. Reproducibilidad

La semilla es fija (`20261201`): cada ejecución produce exactamente los mismos datos. Así una práctica puede repetirse y compararse. Restaurar el estado inicial, por ejemplo tras una sesión de ejercicios:

```
python backend/generators/datos_demo.py      (o reiniciar_demo.bat en Windows)
```

## 5. Reglas del entorno

1. Ningún dato real. Los nombres salen de listas de nombres y apellidos comunes, y **pueden coincidir por azar con personas reales**; no representan a nadie.
2. Sin identificadores sanitarios reales.
3. El entorno demo no accede a producción.
4. Los cambios que hace el alumno (validar o rechazar una codificación) solo afectan a la copia de entrenamiento.

## 6. Convención de nombres: dominio nuevo

Se añade el dominio **`IND`** (indicadores) a la convención del documento 03, para `HDI_IND_MENSUALES`.

## 7. Licencia y uso

El proyecto se presenta como **trabajo final del ciclo de Técnico Superior en Documentación y Administración Sanitarias**, con **licencia educativa**: uso de estudio, demostración y docencia. La licencia educativa del producto **no resuelve por sí sola los derechos del material formativo de terceros** (decisión D-02). Mientras el proyecto no salga del ámbito académico, el riesgo es bajo. Si se publica o distribuye fuera, hay que revisarlo.

## 8. Limitaciones

- No es un producto sanitario ni sirve para decisiones clínicas.
- Los precios y la «contratación» de la página de lanzamiento son una **simulación**: no hay pagos ni datos de pago.
- La base SQLite simula Db2 pero no reproduce sus particularidades (tipos, rendimiento, permisos).
