# Registro de cambios de la documentación

| Fecha | Versión | Cambio |
|---|---|---|
| 2026-12-01 | 0.1 | Informe de auditoría (`00`), inventario de la biblioteca (`01`), servidor simulado y lanzador `.bat` |
| 2026-12-01 | 0.2 | Incorporación del logotipo y el icono en `assets/marca/` y en la interfaz del servidor simulado |
| 2026-12-01 | 0.2 | Documento maestro (`02`) y catálogo maestro de organización (`03`) |
| 2026-12-01 | 0.2 | Datos del catálogo en `database/demo_data/`, esquema `01_organizacion.sql` y carga `02_carga_catalogo.sql` (sin probar en Oracle) |
| 2026-12-01 | 0.2 | El servidor simulado lee el catálogo real en `/catalogo` y `/api/catalogo/*` |
| 2026-12-01 | 0.3 | Recibido el prototipo de diseño (dos versiones). Se conserva la más reciente en `prototipo_diseno/` |
| 2026-12-01 | 0.3 | Entorno demo en Db2 (`04`): generador con semilla fija, esquema y carga Db2 (sin probar), base SQLite que lo simula. 41 códigos CIE verificados en el Tomo I |
| 2026-12-01 | 0.3 | Diseño y presentación (`05`): página de lanzamiento con acceso por perfil y contratación simulada, plataforma con cola de codificación, nueva paleta |
| 2026-12-01 | 0.3 | Contexto: proyecto final de ciclo con licencia educativa. D-02 atenuada, D-08 no aplica, nueva D-09 |
| 2026-12-01 | 0.4 | Decisiones del promotor: D-06 aprobada; nueve filas de la auditoría y Nutrición Clínica (unidad de Endocrinología) confirmadas; D-03 cerrada, no se aportan `AI Data Intelligence Platform` ni `NexoTAD` y se retiran las referencias |
| 2026-12-01 | 0.4 | Catálogo regenerado con esas filas en estado `confirmado` |
| 2026-12-01 | 0.5 | Plan Centro marcado como no disponible en la landing y rechazado por la API (409) |
| 2026-12-01 | 0.6 | Plataforma: módulos de Admisión (camas y episodios) y Documentos conectados a la base demo, con pestañas |
| 2026-12-01 | 0.6 | README general en la raíz del proyecto |
| 2026-12-01 | 0.7 | Landing: sección de tecnologías (implementadas / sin probar / planificadas), aviso de producto educativo con licencia limitada y botones de entrada a la app de demostración |
| 2026-12-01 | 0.8 | Academy (catálogo de 10 cursos y 14 ejercicios autocorregidos con vista docente) y wiki de consulta sobre contenido verificado (`06`) |
| 2026-12-01 | 0.8 | **Corrección:** los códigos CIE de la demo son 41, no 40, y todos están verificados en el Tomo I. Corregido en documentación y landing |
| 2026-12-01 | 0.9 | Rediseño visual: menú lateral con iconos, panel con gráficos SVG (área, anillos, barras), banner, capturas reales en la landing y visor «Así se ve» |

**Regla:** cada documento nuevo o cambio relevante se anota aquí con fecha y versión.
