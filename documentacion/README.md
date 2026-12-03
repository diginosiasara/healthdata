![HealthData Intelligence](../assets/marca/logotipo.png)

# Documentación de HealthData Intelligence

Esta carpeta es la **raíz de toda la documentación** del proyecto.

| Archivo | Contenido |
|---|---|
| `00_informe_auditoria.md` | Auditoría previa a la implementación |
| `01_inventario_biblioteca_conocimiento.csv` | Catálogo de los 238 archivos de la biblioteca |
| `02_documento_maestro.md` | Alcance, backlog, calendario, decisiones y riesgos unificados |
| `03_catalogo_maestro_organizacion.md` | Departamentos corregidos, capítulos CIE, convención de nombres y diccionario de datos |
| `04_entorno_demo_db2.md` | Datos demo ficticios en Db2: contenido, reglas, licencia y limitaciones |
| `05_diseno_y_presentacion.md` | Revisión del prototipo, sistema de diseño y página de lanzamiento |
| `06_academy_y_wiki.md` | Prácticas autocorregidas, catálogo de cursos y wiki de consulta |
| `99_registro_cambios.md` | Historial de cambios |

## Consultarla como wiki

En Windows, ejecute `iniciar_servidor.bat` en la carpeta raíz. Se abre `http://127.0.0.1:8080/`. Otro puerto: `iniciar_servidor.bat 9000`. En otros sistemas: `python3 servidor_simulado.py --port 8080`.

El servidor es una **simulación**: no hay Oracle ni datos reales.

## Restaurar los datos demo

`reiniciar_demo.bat` (o `python backend/generators/datos_demo.py`) regenera la base con la semilla fija.

## Regenerar el catálogo

```
python backend/generators/catalogo_organizacion.py
python backend/generators/catalogo_a_sql.py
```

## Marca

Logotipo e icono en `assets/marca/`. El logotipo pierde contraste sobre fondo oscuro; úsese sobre fondo claro.

## Convención

Documentos nuevos: `NN_titulo_en_minusculas.md`, con fecha, versión y estado en la cabecera. Anotar cada uno en `99_registro_cambios.md`.
