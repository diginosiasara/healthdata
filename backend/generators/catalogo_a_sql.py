#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Convierte los CSV del catalogo maestro en database/schema/02_carga_catalogo.sql (INSERT para Oracle).
Uso: python backend/generators/catalogo_a_sql.py   (ejecutar antes catalogo_organizacion.py)"""
import csv
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
D = RAIZ / "database" / "demo_data"
OUT = RAIZ / "database" / "schema" / "02_carga_catalogo.sql"


def leer(n):
    with open(D / n, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def q(v):
    return "NULL" if v in (None, "") else "'" + str(v).replace("'", "''") + "'"


cat, caps, rel = leer("org_catalogo_maestro.csv"), leer("cie10_capitulos.csv"), leer("org_departamento_capitulo.csv")
L = ["-- Generado por backend/generators/catalogo_a_sql.py. No editar a mano.",
     "-- Requiere 01_organizacion.sql. BORRADOR SIN PROBAR EN ORACLE.", ""]
for r in (x for x in cat if x["tipo"] == "nivel_asistencial"):
    L.append("INSERT INTO hdi_org_niveles (codigo, nombre) VALUES (%s, %s);" % (q(r["codigo"]), q(r["nombre"])))
L.append("")
for r in (x for x in cat if x["tipo"] == "departamento"):
    L.append("INSERT INTO hdi_org_departamentos (codigo, nivel_id, categoria, nombre, origen, estado, notas) "
             "VALUES (%s, (SELECT id FROM hdi_org_niveles WHERE codigo = %s), %s, %s, %s, %s, %s);" % (
                 q(r["codigo"]), q(r["nivel_asistencial"]), q(r["categoria"]), q(r["nombre"]), q(r["origen"]), q(r["estado"]), q(r["notas"])))
L.append("")
for r in (x for x in cat if x["tipo"] == "unidad"):
    L.append("INSERT INTO hdi_org_unidades (codigo, departamento_id, nombre, origen, estado, notas) "
             "VALUES (%s, (SELECT id FROM hdi_org_departamentos WHERE codigo = %s), %s, %s, %s, %s);" % (
                 q(r["codigo"]), q(r["codigo_padre"]), q(r["nombre"]), q(r["origen"]), q(r["estado"]), q(r["notas"])))
L += ["", "INSERT INTO hdi_cod_clasificaciones (codigo, nombre, tipo, edicion) VALUES "
      "('CIE10ES-DX', 'CIE-10-ES Modificación Clínica - Diagnósticos', 'diagnosticos', '6.ª edición enero 2026');", ""]
for r in caps:
    d, h = r["rango_codigos"].split("-")
    L.append("INSERT INTO hdi_cod_cie10_capitulos (clasificacion_id, capitulo, titulo_oficial, rango_desde, rango_hasta, nota_transversal) "
             "VALUES ((SELECT id FROM hdi_cod_clasificaciones WHERE codigo = 'CIE10ES-DX'), %s, %s, %s, %s, %s);" % (
                 r["capitulo"], q(r["titulo_oficial"]), q(d), q(h), q(r["nota_relacion_transversal"])))
L.append("")
for r in rel:
    L.append("INSERT INTO hdi_org_departamento_capitulo (departamento_id, capitulo_id, tipo_relacion, origen) "
             "VALUES ((SELECT id FROM hdi_org_departamentos WHERE codigo = %s), "
             "(SELECT id FROM hdi_cod_cie10_capitulos WHERE capitulo = %s), %s, %s);" % (
                 q(r["codigo_departamento"]), r["capitulo"], q(r["tipo_relacion"]), q(r["origen"])))
L += ["", "COMMIT;", ""]
OUT.write_text("\n".join(L), encoding="utf-8")
print("Escrito %s (%d sentencias INSERT)" % (OUT.name, sum(1 for x in L if x.startswith("INSERT"))))
