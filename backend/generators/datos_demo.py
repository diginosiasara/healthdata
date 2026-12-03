#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera el entorno DEMO/ENTRENAMIENTO de HealthData Intelligence. TODOS LOS DATOS SON FICTICIOS.

Salidas:
  database/db2/01_esquema_db2.sql      DDL para IBM Db2 LUW (esquema HDIDEMO) - SIN PROBAR en Db2
  database/db2/02_carga_db2.clp        comandos IMPORT de los CSV             - SIN PROBAR en Db2
  database/demo_data/db2/*.csv         un CSV por tabla
  database/db2_demo.sqlite             base SQLite que SIMULA el Db2 en el servidor local

Semilla fija: misma ejecucion = mismos datos (practicas repetibles). Uso: python datos_demo.py
Codigos CIE-10-ES: los 40 usados se comprobaron contra el Tomo I (6.a ed. enero 2026).
"""
import csv, random, sqlite3, datetime as dt
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CSV_DIR = RAIZ / "database" / "demo_data" / "db2"
DB2_DIR = RAIZ / "database" / "db2"
SQLITE = RAIZ / "database" / "db2_demo.sqlite"
SEMILLA = 20261201
R = random.Random(SEMILLA)
VERSION_CIE = "CIE-10-ES 6.ª ed. 2026"

# (codigo CIE verificado, descripcion, departamentos plausibles)
DX = [
 ("I10", "Hipertensión esencial (primaria)", ["Medicina de Familia", "Cardiología", "Medicina Interna"]),
 ("E11.9", "Diabetes mellitus tipo 2 sin complicaciones", ["Medicina de Familia", "Endocrinología y Nutrición"]),
 ("E10.9", "Diabetes mellitus tipo 1 sin complicaciones", ["Endocrinología y Nutrición"]),
 ("J45.909", "Asma no especificada, sin complicaciones", ["Neumología", "Pediatría de Atención Primaria"]),
 ("J44.9", "Enfermedad pulmonar obstructiva crónica, no especificada", ["Neumología", "Medicina Interna"]),
 ("J18.9", "Neumonía, microorganismo no especificado", ["Medicina Interna", "Neumología"]),
 ("J20.9", "Bronquitis aguda, no especificada", ["Medicina de Familia"]),
 ("I25.10", "Enfermedad cardiaca aterosclerótica de arteria coronaria nativa sin angina de pecho", ["Cardiología"]),
 ("I50.9", "Insuficiencia cardiaca, no especificada", ["Cardiología", "Medicina Interna"]),
 ("I48.91", "Fibrilación auricular no especificada", ["Cardiología"]),
 ("I63.9", "Infarto cerebral, no especificado", ["Neurología", "Medicina Interna"]),
 ("M17.0", "Artrosis primaria de rodilla, bilateral", ["Traumatología y Cirugía Ortopédica", "Medicina de Familia"]),
 ("M54.50", "Dolor en la parte inferior de la espalda, no especificado", ["Medicina de Familia", "Rehabilitación y Medicina Física"]),
 ("M54.2", "Cervicalgia", ["Medicina de Familia", "Fisioterapia de Atención Primaria"]),
 ("M81.0", "Osteoporosis relacionada con la edad, sin fractura patológica actual", ["Reumatología"]),
 ("K21.9", "Enfermedad por reflujo gastroesofágico sin esofagitis", ["Aparato Digestivo", "Medicina de Familia"]),
 ("K35.80", "Apendicitis aguda no especificada", ["Cirugía General y Digestiva", "Urgencias Hospitalarias"]),
 ("K80.20", "Cálculo de vesícula biliar sin colecistitis sin obstrucción", ["Cirugía General y Digestiva", "Aparato Digestivo"]),
 ("A09", "Gastroenteritis y colitis infecciosas, no especificadas", ["Medicina de Familia", "Urgencias Hospitalarias"]),
 ("N18.9", "Enfermedad renal crónica, no especificada", ["Nefrología"]),
 ("N20.0", "Cálculo del riñón", ["Urología"]),
 ("N40.0", "Hiperplasia prostática benigna sin síntomas de tracto urinario inferior", ["Urología"]),
 ("F32.A", "Depresión, no especificada", ["Psiquiatría y Salud Mental", "Medicina de Familia"]),
 ("F41.9", "Trastorno de ansiedad, no especificado", ["Psiquiatría y Salud Mental", "Medicina de Familia"]),
 ("E78.5", "Hiperlipidemia, no especificada", ["Medicina de Familia", "Endocrinología y Nutrición"]),
 ("E66.9", "Obesidad, no especificada", ["Endocrinología y Nutrición", "Medicina de Familia"]),
 ("E03.9", "Hipotiroidismo, no especificado", ["Endocrinología y Nutrición"]),
 ("D64.9", "Anemia, no especificada", ["Hematología", "Medicina de Familia"]),
 ("G43.909", "Migraña, no especificada, no intratable, sin estatus migrañoso", ["Neurología"]),
 ("G40.909", "Epilepsia, no especificada, no intratable, sin estado de mal epiléptico", ["Neurología"]),
 ("R07.9", "Dolor torácico, no especificado", ["Urgencias Hospitalarias", "Cardiología"]),
 ("R10.9", "Dolor abdominal no especificado", ["Urgencias Hospitalarias", "Medicina de Familia"]),
 ("R51.9", "Cefalea, no especificada", ["Medicina de Familia", "Neurología"]),
 ("L40.0", "Psoriasis vulgar", ["Dermatología"]),
 ("L30.9", "Dermatitis, no especificada", ["Dermatología", "Medicina de Familia"]),
 ("H25.9", "Catarata senil, no especificada", ["Oftalmología"]),
 ("B34.9", "Infección viral, no especificada", ["Pediatría de Atención Primaria", "Medicina de Familia"]),
 ("O80", "Admisión para el parto a término no complicado", ["Obstetricia"]),
 ("Z38.00", "Nacido vivo único, parto vaginal", ["Pediatría y Neonatología (hospitalaria)"]),
 ("Z23", "Contacto para vacunación", ["Enfermería Familiar y Comunitaria", "Pediatría de Atención Primaria"]),
 ("Z00.00", "Contacto para reconocimiento médico general", ["Medicina de Familia"]),
]
NOM_F = "Alba Ana Beatriz Carla Elena Eva Fátima Inés Julia Laura Marta Nerea Paula Sara Vera".split()
NOM_M = "Álvaro Andrés Bruno Carlos Daniel Emilio Gabriel Hugo Iván Lucas Mateo Óscar Raúl Tomás Yago".split()
APELL = "Aguirre Blanco Cabrera Delgado Escudero Ferrer Gallego Herrero Ibáñez Jiménez Lozano Marín Navarro Ortega Prieto Quintana Rubio Salvador Tejada Urbano Vidal Zamora".split()
MUNI = ["Villaverde Demo", "Rioseco Demo", "Altamira Demo", "Costa Verde Demo", "Monteclaro Demo"]
CATS = ["Médico/a", "Enfermero/a", "Técnico/a de documentación", "Administrativo/a", "Codificador/a"]
TIPO_DOC = ["Informe de consulta", "Informe de alta", "Informe de urgencias", "Informe de prueba diagnóstica", "Solicitud administrativa", "Justificante de asistencia"]
EST_EXP = ["Abierto", "En tramitación", "Documentación pendiente", "Resuelto", "Archivado"]
TIPO_SOL = ["Copia de informe", "Justificante", "Actualización de datos", "Consulta administrativa", "Acceso a información"]

# columnas: (nombre, tipo, restricciones)
ESQ = {
 "HDI_ORG_CENTROS": [("id", "INTEGER", "NOT NULL PRIMARY KEY"), ("codigo", "VARCHAR(20)", "NOT NULL"), ("nombre", "VARCHAR(100)", "NOT NULL"), ("tipo", "VARCHAR(20)", "NOT NULL"), ("municipio", "VARCHAR(60)", ""), ("ficticio", "SMALLINT", "NOT NULL DEFAULT 1")],
 "HDI_ORG_PROFESIONALES": [("id", "INTEGER", "NOT NULL PRIMARY KEY"), ("codigo", "VARCHAR(20)", "NOT NULL"), ("nombre", "VARCHAR(100)", "NOT NULL"), ("categoria", "VARCHAR(40)", "NOT NULL"), ("centro_id", "INTEGER", "NOT NULL"), ("departamento", "VARCHAR(20)", "NOT NULL"), ("ficticio", "SMALLINT", "NOT NULL DEFAULT 1")],
 "HDI_ORG_CAMAS": [("id", "INTEGER", "NOT NULL PRIMARY KEY"), ("codigo", "VARCHAR(20)", "NOT NULL"), ("centro_id", "INTEGER", "NOT NULL"), ("planta", "SMALLINT", "NOT NULL"), ("estado", "VARCHAR(20)", "NOT NULL"), ("ficticio", "SMALLINT", "NOT NULL DEFAULT 1")],
 "HDI_CLI_PACIENTES": [("id", "INTEGER", "NOT NULL PRIMARY KEY"), ("codigo", "VARCHAR(20)", "NOT NULL"), ("nombre", "VARCHAR(100)", "NOT NULL"), ("sexo", "CHAR(1)", "NOT NULL"), ("fecha_nacimiento", "DATE", "NOT NULL"), ("centro_id", "INTEGER", "NOT NULL"), ("ficticio", "SMALLINT", "NOT NULL DEFAULT 1")],
 "HDI_CLI_EPISODIOS": [("id", "INTEGER", "NOT NULL PRIMARY KEY"), ("codigo", "VARCHAR(20)", "NOT NULL"), ("paciente_id", "INTEGER", "NOT NULL"), ("centro_id", "INTEGER", "NOT NULL"), ("profesional_id", "INTEGER", "NOT NULL"), ("departamento", "VARCHAR(20)", "NOT NULL"), ("tipo", "VARCHAR(20)", "NOT NULL"), ("fecha_inicio", "DATE", "NOT NULL"), ("fecha_fin", "DATE", ""), ("cama_id", "INTEGER", ""), ("ficticio", "SMALLINT", "NOT NULL DEFAULT 1")],
 "HDI_CLI_DIAGNOSTICOS": [("id", "INTEGER", "NOT NULL PRIMARY KEY"), ("episodio_id", "INTEGER", "NOT NULL"), ("codigo_cie", "VARCHAR(10)", "NOT NULL"), ("descripcion", "VARCHAR(160)", "NOT NULL"), ("tipo", "VARCHAR(12)", "NOT NULL"), ("confianza", "SMALLINT", "NOT NULL"), ("estado", "VARCHAR(12)", "NOT NULL"), ("version_clasificacion", "VARCHAR(40)", "NOT NULL"), ("ficticio", "SMALLINT", "NOT NULL DEFAULT 1")],
 "HDI_EXP_EXPEDIENTES": [("id", "INTEGER", "NOT NULL PRIMARY KEY"), ("codigo", "VARCHAR(20)", "NOT NULL"), ("paciente_id", "INTEGER", "NOT NULL"), ("responsable_id", "INTEGER", "NOT NULL"), ("estado", "VARCHAR(30)", "NOT NULL"), ("fecha_apertura", "DATE", "NOT NULL"), ("fecha_cierre", "DATE", ""), ("ficticio", "SMALLINT", "NOT NULL DEFAULT 1")],
 "HDI_DOC_DOCUMENTOS": [("id", "INTEGER", "NOT NULL PRIMARY KEY"), ("codigo", "VARCHAR(20)", "NOT NULL"), ("episodio_id", "INTEGER", "NOT NULL"), ("tipo", "VARCHAR(40)", "NOT NULL"), ("estado", "VARCHAR(20)", "NOT NULL"), ("version", "SMALLINT", "NOT NULL"), ("fecha", "DATE", "NOT NULL"), ("ficticio", "SMALLINT", "NOT NULL DEFAULT 1")],
 "HDI_EXP_SOLICITUDES": [("id", "INTEGER", "NOT NULL PRIMARY KEY"), ("codigo", "VARCHAR(20)", "NOT NULL"), ("paciente_id", "INTEGER", "NOT NULL"), ("tipo", "VARCHAR(40)", "NOT NULL"), ("estado", "VARCHAR(20)", "NOT NULL"), ("fecha", "DATE", "NOT NULL"), ("dias_tramitacion", "SMALLINT", ""), ("ficticio", "SMALLINT", "NOT NULL DEFAULT 1")],
 "HDI_IND_MENSUALES": [("id", "INTEGER", "NOT NULL PRIMARY KEY"), ("mes", "CHAR(7)", "NOT NULL"), ("centro_id", "INTEGER", "NOT NULL"), ("episodios", "INTEGER", "NOT NULL"), ("documentos", "INTEGER", "NOT NULL"), ("expedientes_abiertos", "INTEGER", "NOT NULL"), ("dias_medios_tramitacion", "DECIMAL(5,1)", ""), ("ficticio", "SMALLINT", "NOT NULL DEFAULT 1")],
 "HDI_FOR_USUARIOS_PRACTICAS": [("id", "INTEGER", "NOT NULL PRIMARY KEY"), ("codigo", "VARCHAR(20)", "NOT NULL"), ("perfil", "VARCHAR(20)", "NOT NULL"), ("curso_actual", "VARCHAR(10)", ""), ("progreso", "SMALLINT", "NOT NULL"), ("ficticio", "SMALLINT", "NOT NULL DEFAULT 1")],
}
FK = {"HDI_ORG_PROFESIONALES": ["centro_id>HDI_ORG_CENTROS"], "HDI_ORG_CAMAS": ["centro_id>HDI_ORG_CENTROS"], "HDI_CLI_PACIENTES": ["centro_id>HDI_ORG_CENTROS"],
      "HDI_CLI_EPISODIOS": ["paciente_id>HDI_CLI_PACIENTES", "centro_id>HDI_ORG_CENTROS", "profesional_id>HDI_ORG_PROFESIONALES"],
      "HDI_CLI_DIAGNOSTICOS": ["episodio_id>HDI_CLI_EPISODIOS"], "HDI_EXP_EXPEDIENTES": ["paciente_id>HDI_CLI_PACIENTES", "responsable_id>HDI_ORG_PROFESIONALES"],
      "HDI_DOC_DOCUMENTOS": ["episodio_id>HDI_CLI_EPISODIOS"], "HDI_EXP_SOLICITUDES": ["paciente_id>HDI_CLI_PACIENTES"], "HDI_IND_MENSUALES": ["centro_id>HDI_ORG_CENTROS"]}


def ddl(schema):
    pre = (schema + ".") if schema else ""
    out = []
    for t, cols in ESQ.items():
        lin = ["  %s %s %s" % (c, ty, k) for c, ty, k in cols]
        for i, f in enumerate(FK.get(t, [])):
            col, ref = f.split(">")
            lin.append("  CONSTRAINT FK_%s_%d FOREIGN KEY (%s) REFERENCES %s%s (id)" % (t[4:24], i + 1, col, pre, ref))
        out.append("CREATE TABLE %s%s (\n%s\n);" % (pre, t, ",\n".join(l.rstrip() for l in lin)))
    return "\n\n".join(out)


def fecha(d0, d1):
    return d0 + dt.timedelta(days=R.randrange((d1 - d0).days + 1))


def nombre(sexo=None):
    sexo = sexo or R.choice("MF")
    return "%s %s %s" % (R.choice(NOM_F if sexo == "F" else NOM_M), R.choice(APELL), R.choice(APELL))


def main():
    cat = {}
    with open(RAIZ / "database" / "demo_data" / "org_catalogo_maestro.csv", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f, delimiter=";"):
            if r["tipo"] == "departamento":
                cat[r["nombre"]] = r["codigo"]
    deps_all = sorted(cat.values())
    D0, D1 = dt.date(2024, 12, 1), dt.date(2026, 11, 30)
    T = {k: [] for k in ESQ}
    for i in range(1, 11):
        hosp = i <= 3
        T["HDI_ORG_CENTROS"].append([i, "CEN-DEMO-%02d" % i, ("Hospital Demo %d" if hosp else "Centro de Salud Demo %d") % i, "hospital" if hosp else "centro_salud", R.choice(MUNI), 1])
    for i in range(1, 41):
        T["HDI_ORG_PROFESIONALES"].append([i, "PROF-DEMO-%03d" % i, nombre(), R.choice(CATS), R.randint(1, 10), R.choice(deps_all), 1])
    for i in range(1, 61):
        T["HDI_ORG_CAMAS"].append([i, "CAMA-%02d" % i, (i - 1) % 3 + 1, R.randint(1, 4), R.choices(["Ocupada", "Libre", "Limpieza"], [5, 4, 1])[0], 1])
    for i in range(1, 501):
        sx = R.choice("MF")
        T["HDI_CLI_PACIENTES"].append([i, "PAC-DEMO-%05d" % i, nombre(sx), sx, fecha(dt.date(1930, 1, 1), dt.date(2024, 10, 1)).isoformat(), R.randint(1, 10), 1])
    prof_dep = {p[0]: p[5] for p in T["HDI_ORG_PROFESIONALES"]}
    dnx = 0
    for i in range(1, 1501):
        dx = R.choice(DX)
        dep = cat[R.choice(dx[2])]
        tipo = "urgencias" if "Urgencias" in dx[2][0] else R.choices(["consulta", "ingreso"], [7, 3])[0]
        ini = fecha(D0, D1)
        fin = (ini + dt.timedelta(days=R.randint(2, 9))).isoformat() if tipo == "ingreso" else ini.isoformat()
        pro = R.choice([p for p in T["HDI_ORG_PROFESIONALES"]])[0]
        cama = R.randint(1, 60) if tipo == "ingreso" else ""
        T["HDI_CLI_EPISODIOS"].append([i, "EP-DEMO-%04d" % i, R.randint(1, 500), R.randint(1, 10), pro, dep, tipo, ini.isoformat(), fin, cama, 1])
        # 1200 diagnosticos: los 1200 primeros episodios reciben un diagnostico principal propuesto
        if i <= 1200:
            dnx += 1
            est = R.choices(["Pendiente", "Validado", "Rechazado"], [5, 4, 1])[0]
            T["HDI_CLI_DIAGNOSTICOS"].append([dnx, i, dx[0], dx[1], "principal", R.randint(60, 98), est, VERSION_CIE, 1])
    for i in range(1, 501):
        ab = fecha(D0, D1)
        est = R.choice(EST_EXP)
        cierre = (ab + dt.timedelta(days=R.randint(5, 60))).isoformat() if est in ("Resuelto", "Archivado") else ""
        T["HDI_EXP_EXPEDIENTES"].append([i, "EXP-DEMO-%04d" % i, R.randint(1, 500), R.randint(1, 40), est, ab.isoformat(), cierre, 1])
    for i in range(1, 1001):
        T["HDI_DOC_DOCUMENTOS"].append([i, "DOC-DEMO-%04d" % i, R.randint(1, 1500), R.choice(TIPO_DOC), R.choices(["Validado", "En revisión", "Obsoleto"], [6, 3, 1])[0], R.randint(1, 3), fecha(D0, D1).isoformat(), 1])
    for i in range(1, 301):
        est = R.choice(["Recibida", "En tramitación", "Resuelta"])
        T["HDI_EXP_SOLICITUDES"].append([i, "SOL-DEMO-%04d" % i, R.randint(1, 500), R.choice(TIPO_SOL), est, fecha(D0, D1).isoformat(), R.randint(1, 20) if est == "Resuelta" else "", 1])
    n = 0
    for m in range(24):
        y, mo = divmod(11 + m, 12)
        mes = "%d-%02d" % (2024 + y, mo + 1)
        for c in range(1, 11):
            n += 1
            T["HDI_IND_MENSUALES"].append([n, mes, c, R.randint(8, 22), R.randint(5, 14), R.randint(2, 9), round(R.uniform(6, 16), 1), 1])
    perfiles = ["Alumno"] * 17 + ["Docente"] * 2 + ["Administrador"]
    for i in range(1, 21):
        T["HDI_FOR_USUARIOS_PRACTICAS"].append([i, "USR-DEMO-%02d" % i, perfiles[i - 1], R.choice(["HDA-003", "HDA-004", "HDA-005", "HDA-006", "HDA-007"]), R.randint(0, 100), 1])

    CSV_DIR.mkdir(parents=True, exist_ok=True); DB2_DIR.mkdir(parents=True, exist_ok=True)
    for t, filas in T.items():
        with open(CSV_DIR / (t + ".csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f); w.writerow([c[0] for c in ESQ[t]]); w.writerows(filas)
    cab = "-- Generado por backend/generators/datos_demo.py. DATOS FICTICIOS. SIN PROBAR EN Db2.\n-- Entorno: DEMO / ENTRENAMIENTO (solo lectura desde Oracle). Licencia educativa.\n\n"
    (DB2_DIR / "01_esquema_db2.sql").write_text(cab + "CREATE SCHEMA HDIDEMO;\n\n" + ddl("HDIDEMO") + "\n", encoding="utf-8")
    clp = [cab.replace("--", "--"), "CONNECT TO HDIDEMO;", ""]
    for t in ESQ:
        clp.append("IMPORT FROM 'database/demo_data/db2/%s.csv' OF DEL SKIPCOUNT 1 INSERT INTO HDIDEMO.%s;" % (t, t))
    clp += ["", "CONNECT RESET;", ""]
    (DB2_DIR / "02_carga_db2.clp").write_text("\n".join(clp), encoding="utf-8")

    if SQLITE.exists():
        SQLITE.unlink()
    con = sqlite3.connect(SQLITE)
    con.executescript(ddl(""))
    for t, filas in T.items():
        con.executemany("INSERT INTO %s VALUES (%s)" % (t, ",".join("?" * len(ESQ[t]))), [[(None if v == "" else v) for v in r] for r in filas])
    con.executescript("CREATE TABLE HDI_DEM_CONTROL (clave TEXT PRIMARY KEY, valor TEXT);"
                      "CREATE TABLE HDI_DEM_CONTRATACIONES (id INTEGER PRIMARY KEY AUTOINCREMENT, referencia TEXT, plan TEXT, nombre TEXT, organizacion TEXT, creado TEXT);")
    con.executemany("INSERT INTO HDI_DEM_CONTROL VALUES (?,?)", [("semilla", str(SEMILLA)), ("version_cie", VERSION_CIE), ("motor", "SQLite (simula Db2 LUW)"),
                    ("esquema", "HDIDEMO"), ("generado", dt.date.today().isoformat()), ("datos", "100% ficticios")])
    con.commit()
    # comprobaciones de integridad referencial y volumenes
    con.execute("PRAGMA foreign_keys=ON")
    malos = con.execute("PRAGMA foreign_key_check").fetchall()
    assert not malos, malos[:3]
    vol = {t: con.execute("SELECT COUNT(*) FROM %s" % t).fetchone()[0] for t in ESQ}
    con.close()
    print("OK (semilla %d). Integridad referencial sin errores." % SEMILLA)
    for t, v in vol.items():
        print("  %-28s %5d" % (t, v))


if __name__ == "__main__":
    main()
