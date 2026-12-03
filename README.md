![HealthData Intelligence](assets/marca/logotipo.png)

# HealthData Intelligence

Plataforma educativa de gestión documental, codificación CIE-10-ES 2026 e indicadores sanitarios. Proyecto final del ciclo de Técnico Superior en Documentación y Administración Sanitarias. **Licencia educativa. Todos los datos son ficticios. No es un producto sanitario.**

## Arranque rápido

**Windows:** doble clic en `iniciar_servidor.bat`. Se abre `http://127.0.0.1:8080/`. Necesita Python 3.8 o superior, sin instalar nada más.
**Otros sistemas:** `python3 servidor_simulado.py --port 8080`

Para restaurar los datos demo: `reiniciar_demo.bat`.

## Cómo acceder a la app

1. Descomprima el ZIP en una carpeta (no la ejecute desde dentro del ZIP).
2. **Windows:** doble clic en `iniciar_servidor.bat`. Se abre el navegador en `http://127.0.0.1:8080/` (página de presentación).
3. Pulse **«Entrar en la app de demostración»** o elija un perfil (Alumno, Docente, Administrador). No hace falta contraseña.
4. Navegue por las pestañas: Panel, Admisión, Documentos, Academy y Wiki.
5. Para cerrar el servidor, cierre la ventana negra o pulse Ctrl+C.

Si no abre: compruebe que Python 3.8+ está instalado (`python --version`) o pruebe otro puerto con `iniciar_servidor.bat 9000` y abra `http://127.0.0.1:9000/`. Solo es accesible desde su propio ordenador.

## Qué hay en cada carpeta

| Carpeta | Contenido |
|---|---|
| `documentacion/` | Toda la documentación. Empezar por `README.md` |
| `web/` | Página de lanzamiento |
| `assets/marca/` | Logotipo, icono y favicon |
| `assets/capturas/` | Capturas reales de la app para la página de presentación |
| `database/` | Esquemas Oracle y Db2, catálogo y datos demo |
| `backend/generators/` | Generadores reproducibles de catálogo y datos ficticios |
| `prototipo_diseno/` | Prototipo de diseño de referencia (no ejecutable) |

## Estado honesto

- El **Db2 está simulado** con SQLite. El esquema y la carga de Db2 están generados pero **sin probar en Db2**.
- El esquema Oracle del catálogo está **sin probar en Oracle**.
- Solo hay 41 códigos CIE-10-ES verificados; el catálogo completo está pendiente.
- Implementado: página de lanzamiento, panel, codificación, admisión, documentos, Academy (14 ejercicios) y wiki. Pendiente: indicadores detallados y vista del paciente.
- La contratación de la página de lanzamiento es una simulación. El plan Centro figura como no disponible.
- La biblioteca de conocimiento original (los 16 ZIP) **no está incluida**. Solo se incluye su inventario.
