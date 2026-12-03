![HealthData Intelligence](../assets/marca/logotipo.png)

# Academy y wiki

**Documento:** 06 · **Fecha:** 1 de diciembre de 2026 · **Versión:** 0.1 · **Estado:** borrador

## 1. Academy (`/plataforma/academy`)

Catálogo de los diez cursos HDA-001 a HDA-010 con el estado real del material (disponible, parcial o por redactar) y **14 ejercicios autocorregidos** sobre los datos ficticios de la demo.

| Curso | Ejercicios | Contenido |
|---|---:|---|
| HDA-005 Codificación CIE-10-ES | 6 | Ubicar un código en su capítulo, según los rangos del Tomo I |
| HDA-006 Indicadores y actividad | 5 | Preguntas numéricas que se resuelven con una consulta SQL |
| HDA-008 Uso responsable de la IA | 3 | Casos de criterio: validación profesional y datos ficticios |

Los demás cursos aparecen como «en preparación». No se ha inventado contenido para ellos.

**Cómo corrige**
- Las respuestas numéricas se calculan contra la base en el momento de corregir.
- Los ejercicios sobre episodios usan solo los datos iniciales (id ≤ 1500), de modo que el resultado no cambia aunque el alumno cree episodios nuevos en Admisión.
- Si el alumno falla un ejercicio numérico, **no se le muestra el resultado**; solo cuando acierta.
- Los intentos se guardan por perfil. Restaurar los datos demo los borra.

**Perfiles:** Alumno ve sus ejercicios y su progreso. Docente y Administrador ven además la **solución** de cada ejercicio y los **resultados del grupo** (intentos y aciertos por ejercicio). **El perfil es solo de demostración: no hay contraseña ni seguridad real.**

**Origen del contenido:** los ejercicios son contenido propio del proyecto. No se han copiado ejercicios del material de terceros.

## 2. Wiki (`/plataforma/wiki`)

Buscador que consulta **solo contenido verificado del proyecto**: los 41 códigos CIE-10-ES, los 22 capítulos, los departamentos y las unidades. Las **fuentes de la biblioteca** (los archivos de estudio) aparecen **sin su contenido** y marcadas como «pendiente de validar», conforme a la regla de que nada sin validar se sirve como conocimiento.

## 3. Limitaciones

- La wiki no incluye todavía el contenido de la biblioteca: falta validarlo, resolver la edición CIE (B-01) y aclarar derechos (D-02).
- Con solo 41 códigos, la búsqueda de códigos es una muestra, no el catálogo completo.
- No hay cursos redactados; solo catálogo y prácticas.
- No hay autenticación real ni control de acceso.

## 4. Pendiente

Redactar los contenidos de HDA-001 y HDA-002 (manual de usuario) cuando la aplicación esté estable. Cargar el catálogo CIE completo desde las tablas oficiales. Añadir ejercicios de documentación y expedientes.
