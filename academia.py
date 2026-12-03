# -*- coding: utf-8 -*-
"""Academy (practicas autocorregidas) y Wiki (busqueda) de HealthData Intelligence.

Las respuestas numericas se calculan contra la base demo en el momento de corregir.
Los ejercicios sobre episodios usan solo los datos iniciales (id <= 1500), para que el
resultado no cambie aunque el alumno cree episodios nuevos en el modulo de admision.
Los ejercicios de criterio (uso responsable) son contenido propio del proyecto.
"""
import csv
import random
import sqlite3
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
DB = RAIZ / "database" / "db2_demo.sqlite"
DATOS = RAIZ / "database" / "demo_data"
INVENTARIO = RAIZ / "documentacion" / "01_inventario_biblioteca_conocimiento.csv"

CURSOS = [  # codigo, curso, destinatarios, material (estado segun la auditoria)
    ("HDA-001", "Introducción a HealthData Intelligence", "Todos los trabajadores", "Por redactar"),
    ("HDA-002", "Acceso, navegación y seguridad", "Todos los trabajadores", "Por redactar"),
    ("HDA-003", "Gestión documental sanitaria", "Usuarios de documentación", "Material disponible"),
    ("HDA-004", "Gestión de expedientes y procedimientos", "Personal administrativo", "Material parcial"),
    ("HDA-005", "Introducción a la codificación CIE-10-ES", "Personal autorizado", "Material disponible"),
    ("HDA-006", "Indicadores y actividad asistencial", "Responsables y gestores", "Material disponible"),
    ("HDA-007", "Informes y cuadros de mando", "Responsables y gestores", "Material disponible"),
    ("HDA-008", "Uso responsable del asistente IA", "Usuarios del asistente", "Por redactar"),
    ("HDA-009", "Auditoría, permisos y trazabilidad", "Administradores y responsables", "Por redactar"),
    ("HDA-010", "Resolución de incidencias", "Usuarios de soporte", "Por redactar"),
]

CODIGOS_CAP = ["I10", "E11.9", "J45.909", "K35.80", "O80", "Z23"]

NUMERICOS = [  # id, enunciado, SQL de solucion
    ("N1", "¿Cuántos pacientes de la demo son de sexo F?", "SELECT COUNT(*) FROM HDI_CLI_PACIENTES WHERE sexo = 'F'"),
    ("N2", "¿Cuántos episodios iniciales (id ≤ 1500) son de tipo «ingreso»?", "SELECT COUNT(*) FROM HDI_CLI_EPISODIOS WHERE id <= 1500 AND tipo = 'ingreso'"),
    ("N3", "¿Cuántas camas están en estado «Libre»?", "SELECT COUNT(*) FROM HDI_ORG_CAMAS WHERE estado = 'Libre'"),
    ("N4", "¿Cuántos expedientes están en estado «Documentación pendiente»?", "SELECT COUNT(*) FROM HDI_EXP_EXPEDIENTES WHERE estado = 'Documentación pendiente'"),
    ("N5", "¿Cuántos episodios iniciales (id ≤ 1500) se atendieron en el centro CEN-DEMO-01?",
     "SELECT COUNT(*) FROM HDI_CLI_EPISODIOS e JOIN HDI_ORG_CENTROS c ON c.id = e.centro_id WHERE e.id <= 1500 AND c.codigo = 'CEN-DEMO-01'"),
]

CRITERIO = [  # id, enunciado, correcta, distractores, explicacion
    ("R1", "El sistema propone el código I10 con un 62 % de confianza. ¿Qué haces?",
     "Lo reviso con la documentación del episodio y lo valido o rechazo yo",
     ["Lo acepto, porque lo propone el sistema", "Lo rechazo siempre que la confianza sea inferior al 90 %", "Lo envío al paciente para que lo confirme"],
     "La propuesta es orientativa. Ningún umbral de confianza sustituye la validación del profesional."),
    ("R2", "¿Puedes introducir datos reales de pacientes en esta demo?",
     "No: la demo es solo para datos ficticios",
     ["Sí, si el paciente da su permiso verbal", "Sí, pero solo nombres sin apellidos", "Sí, en el entorno de prácticas"],
     "El entorno es educativo y todos sus datos son ficticios. Los datos reales exigirían autorización, base jurídica y evaluación de impacto."),
    ("R3", "¿Puede la IA asignar un código diagnóstico definitivo?",
     "No: la asignación definitiva requiere validación profesional",
     ["Sí, si el código aparece en la clasificación", "Sí, cuando el episodio ya está cerrado", "Sí, si el departamento lo autoriza"],
     "La IA puede localizar y proponer. La decisión de codificación corresponde al profesional."),
]


def _con():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    con.execute("CREATE TABLE IF NOT EXISTS HDI_FOR_INTENTOS (id INTEGER PRIMARY KEY AUTOINCREMENT, perfil TEXT, ejercicio TEXT, correcto INTEGER, creado TEXT)")
    return con


def _csv(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def capitulos():
    return _csv(DATOS / "cie10_capitulos.csv")


def capitulo_de(codigo):
    """Capitulo CIE-10-ES de un codigo, a partir de los rangos del Tomo I (primeros 3 caracteres)."""
    c3 = codigo[:3]
    for c in capitulos():
        d, h = c["rango_codigos"].split("-")
        if d <= c3 <= h:
            return c
    return None


def _opciones(correcta, distractores, semilla):
    o = [correcta] + list(distractores)
    random.Random(semilla).shuffle(o)
    return o


def ejercicios(solucion=False):
    """Catalogo de ejercicios. Con solucion=True incluye la respuesta (vista docente)."""
    con = _con()
    caps = capitulos()
    out = []
    for i, cod in enumerate(CODIGOS_CAP, 1):
        d = con.execute("SELECT descripcion FROM HDI_CLI_DIAGNOSTICOS WHERE codigo_cie=? LIMIT 1", (cod,)).fetchone()
        ok = capitulo_de(cod)
        otros = [c["titulo_oficial"] for c in caps if c["capitulo"] != ok["capitulo"]]
        random.Random(i).shuffle(otros)
        e = {"id": "C%d" % i, "curso": "HDA-005", "tipo": "opcion",
             "enunciado": "¿A qué capítulo de la CIE-10-ES pertenece el código %s (%s)?" % (cod, d["descripcion"] if d else cod),
             "opciones": _opciones(ok["titulo_oficial"], otros[:3], i)}
        if solucion:
            e["solucion"] = "Capítulo %s: %s (rango %s)" % (ok["capitulo"], ok["titulo_oficial"], ok["rango_codigos"])
        out.append(e)
    for id_, enun, sql in NUMERICOS:
        e = {"id": id_, "curso": "HDA-006", "tipo": "numero", "enunciado": enun}
        if solucion:
            e["solucion"] = "%d  ←  %s" % (con.execute(sql).fetchone()[0], sql)
        out.append(e)
    for id_, enun, ok, mal, expl in CRITERIO:
        e = {"id": id_, "curso": "HDA-008", "tipo": "opcion", "enunciado": enun, "opciones": _opciones(ok, mal, id_)}
        if solucion:
            e["solucion"] = ok + ". " + expl
        out.append(e)
    con.close()
    return out


def corregir(perfil, ejercicio, respuesta):
    con = _con()
    correcto, explicacion = False, ""
    try:
        if ejercicio.startswith("C") and ejercicio[1:].isdigit() and 1 <= int(ejercicio[1:]) <= len(CODIGOS_CAP):
            cod = CODIGOS_CAP[int(ejercicio[1:]) - 1]
            ok = capitulo_de(cod)
            correcto = respuesta == ok["titulo_oficial"]
            explicacion = "Capítulo %s: %s (rango %s)." % (ok["capitulo"], ok["titulo_oficial"], ok["rango_codigos"])
        elif ejercicio in [n[0] for n in NUMERICOS]:
            _, _, sql = next(n for n in NUMERICOS if n[0] == ejercicio)
            esperado = con.execute(sql).fetchone()[0]
            try:
                correcto = int(str(respuesta).strip()) == esperado
            except ValueError:
                correcto = False
            explicacion = ("Resultado: %d. Consulta: %s" % (esperado, sql)) if correcto else "No coincide. Revisa tu consulta y vuelve a intentarlo."
        elif ejercicio in [c[0] for c in CRITERIO]:
            _, _, ok, _, expl = next(c for c in CRITERIO if c[0] == ejercicio)
            correcto = respuesta == ok
            explicacion = expl
        else:
            return None
        con.execute("INSERT INTO HDI_FOR_INTENTOS (perfil, ejercicio, correcto, creado) VALUES (?,?,?,?)",
                    (perfil, ejercicio, int(correcto), datetime.now().isoformat(timespec="seconds")))
        con.commit()
    finally:
        con.close()
    return {"correcto": correcto, "explicacion": explicacion}


def progreso(perfil):
    con = _con()
    r = {x["ejercicio"] for x in con.execute("SELECT DISTINCT ejercicio FROM HDI_FOR_INTENTOS WHERE perfil=? AND correcto=1", (perfil,))}
    con.close()
    return r


def resultados():
    con = _con()
    r = [dict(x) for x in con.execute("SELECT ejercicio, COUNT(*) intentos, SUM(correcto) aciertos FROM HDI_FOR_INTENTOS GROUP BY ejercicio ORDER BY ejercicio")]
    con.close()
    return r


def buscar_wiki(q):
    """Busca solo en contenido verificado del proyecto. Las fuentes de la biblioteca se listan sin su contenido."""
    q = q.strip().lower()
    if len(q) < 2:
        return None
    con = _con()
    cods = [dict(x) for x in con.execute(
        "SELECT DISTINCT codigo_cie codigo, descripcion FROM HDI_CLI_DIAGNOSTICOS WHERE LOWER(codigo_cie) LIKE ? OR LOWER(descripcion) LIKE ? ORDER BY codigo_cie LIMIT 12",
        ("%" + q + "%",) * 2)]
    con.close()
    cat = _csv(DATOS / "org_catalogo_maestro.csv")
    nombre = {f["codigo"]: f["nombre"] for f in cat}
    deps = [{"codigo": f["codigo"], "nombre": f["nombre"], "tipo": f["tipo"], "padre": nombre.get(f["codigo_padre"], "")}
            for f in cat if f["tipo"] != "nivel_asistencial" and q in f["nombre"].lower()][:15]
    caps = [c for c in capitulos() if q in c["titulo_oficial"].lower() or q in c["rango_codigos"].lower()]
    fuentes = [{"id": f["id"], "asignatura": f["asignatura"], "archivo": f["ruta_original"].split("/")[-1], "modulo": f["modulo_hdi"], "estado": f["estado_validacion"]}
               for f in _csv(INVENTARIO) if q in (f["ruta_original"] + " " + f["asignatura"]).lower()][:8]
    return {"codigos": cods, "capitulos": caps, "departamentos": deps, "fuentes": fuentes}
