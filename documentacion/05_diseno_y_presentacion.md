![HealthData Intelligence](../assets/marca/logotipo.png)

# Diseño de la aplicación y página de lanzamiento

**Documento:** 05 · **Fecha:** 1 de diciembre de 2026 · **Versión:** 0.1 · **Estado:** borrador

## 1. Revisión del prototipo aportado

Se recibieron dos versiones del prototipo (`prototipo_diseno/`). La segunda es la más reciente y añade gráficos, acciones rápidas y tarjetas de progreso.

| Aspecto | Valoración |
|---|---|
| Lenguaje visual | Sólido: degradado turquesa → azul → violeta tomado del logotipo, tarjetas muy redondeadas, modo oscuro |
| Estructura | Nueve módulos coherentes con el backlog |
| Accesibilidad | Buenas bases: foco visible, objetivos táctiles de 44 px, respeta «reducir movimiento» |
| Límite técnico | No ejecutable fuera de su entorno: rutas `container:///` y un endpoint `actions` inexistente |
| Datos | Incrustados en el código, no conectados a la base |
| Contenido | Incluye datos de decisiones (D-01…) dentro de la interfaz del usuario final, que no es su sitio |

## 2. Sistema de diseño aplicado

| Elemento | Valor |
|---|---|
| Colores | Turquesa `#00B8A9`, azul `#2A7ABF`, violeta `#5B3FBF`, fondo `#F4F7FB`, tinta `#102A2A` |
| Tipografías | Plus Jakarta Sans (texto) y Fraunces (titulares), con alternativa del sistema si no hay conexión |
| Tarjetas | Radio 22–26 px, borde fino y sombra suave |
| Botón principal | Degradado de la marca, forma de píldora |
| Estados | Pendiente (ámbar), Validado (verde), Rechazado (rosa) |
| Modo oscuro | Automático según el sistema |
| Logotipo | Siempre sobre fondo claro (ver README) |

## 3. Página de lanzamiento (`web/index.html`, en `/`)

Secciones: aviso de licencia educativa · cabecera con **botón «Entrar en la app de demostración»** (también en la presentación y en el aviso de licencia) · presentación con icono · cifras reales leídas de la base demo · seis funcionalidades · cómo funciona en tres pasos · **tecnologías** en tres bloques (implementadas, diseñadas sin probar, planificadas) · **acceso a la plataforma** por perfil de demostración (Alumno, Docente, Administrador) sin contraseña · **planes con contratación simulada** · **aviso de producto educativo con licencia limitada** · pie con aviso de uso.

**Criterio de la sección de tecnologías:** solo figuran como «implementadas» las que ejecutan hoy en la demo (Python, SQLite que simula Db2, HTML/CSS/JavaScript, API JSON, generador con semilla fija, wiki en Markdown y 41 códigos CIE verificados). Db2, Oracle y SQL/PL/SQL aparecen como «diseñadas, sin probar». Oracle APEX, ORDS, FastAPI, OCR, LLM local, RAG, Power BI y HL7 FHIR aparecen como «planificadas».

**Términos de la licencia mostrados:** uso de estudio, demostración y docencia; sin uso comercial ni distribución fuera del ámbito académico; sin uso clínico; datos ficticios; contratación simulada; el material de terceros conserva sus derechos. Es un resumen de las condiciones declaradas del proyecto, **no un texto jurídico**.

La contratación simulada pide solo un nombre y una organización de ejemplo, avisa de que no se usen datos reales, no recoge datos de pago y devuelve una referencia `SIM-xxxxxxxx` guardada en la base demo. Los precios son ficticios. El plan **Centro** figura como **no disponible**: aparece atenuado, con el botón desactivado, y el servidor rechaza su contratación. Solo se pueden solicitar Educativo e Institución.

## 4. Plataforma (`/plataforma`)

Panel con indicadores leídos de la base, actividad mensual de 24 meses y la **cola de codificaciones**: el alumno filtra, busca, y valida o rechaza cada propuesta. El cambio queda guardado en la copia de entrenamiento y se restaura con `reiniciar_demo.bat`.

## 4 bis. Rediseño visual (v0.9)

| Elemento | Qué cambia |
|---|---|
| Navegación | Menú lateral con degradado de marca e iconos vectoriales; en móvil pasa a barra horizontal |
| Panel | Banner de bienvenida, cinco tarjetas con icono, **gráfico de área** de 24 meses (episodios y documentos, con cuadrícula y datos al pasar el cursor), **anillos** de codificaciones y de tipos de episodio, y **barras** de departamentos |
| Admisión y Documentos | Anillo de camas y de estados documentales |
| Landing | Captura real del panel en perspectiva, visor «Así se ve» con cuatro pantallas, iconos vectoriales en las funcionalidades |
| Técnica | Gráficos SVG generados por el propio servidor, sin librerías externas ni conexión |

Las capturas de `assets/capturas/` son de la app real con datos ficticios. Se generaron sin conexión, por lo que los titulares usan la tipografía de respaldo del sistema; con conexión se verán con Fraunces. Si cambia el diseño, hay que volver a capturarlas.

## 5. Módulos de la plataforma

| Módulo | Ruta | Qué hace |
|---|---|---|
| Panel | `/plataforma` | Indicadores, actividad de 24 meses y cola de codificación (validar o rechazar) |
| Admisión | `/plataforma/admision` | Mapa de 60 camas con estado, alta de un episodio ficticio y listado filtrable por tipo |
| Documentos | `/plataforma/documentos` | Documentos por estado y tipo; validar o marcar como obsoleto los que están en revisión |

Las altas y cambios de estado se guardan en la copia de entrenamiento y se restauran con `reiniciar_demo.bat`. El alta de episodios valida el paciente (`PAC-DEMO-00001` a `00500`), el departamento del catálogo y el tipo.

**Limitación conocida:** el estado de las camas es independiente de los ingresos, por lo que un ingreso puede apuntar a una cama marcada como libre. No refleja ocupación real.

## 6. Pendiente

Llevar al diseño nuevo: indicadores detallados, wiki, Academy y la vista del paciente. El Portal del Paciente sigue aplazado.
