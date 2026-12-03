#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HealthData Intelligence - servidor SIMULADO de desarrollo.

Solo usa la biblioteca estandar de Python (3.8+). No es el sistema real:
no hay Oracle, APEX, ORDS ni datos clinicos. Sirve para:
  - consultar la documentacion del proyecto como una wiki (/docs/)
  - explorar el inventario de la biblioteca de conocimiento (/biblioteca)
  - simular endpoints REST (/api/...) con datos ficticios

Uso:  python servidor_simulado.py [--port 8080] [--host 127.0.0.1]
"""
import argparse
import csv
import html
import json
import mimetypes
import re
import sqlite3
import sys
import uuid
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs, unquote

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
import academia
VERSION_CIE = "CIE-10-ES 6.ª ed. 2026"
DOCS = RAIZ / "documentacion"
INVENTARIO = DOCS / "01_inventario_biblioteca_conocimiento.csv"
ASSETS = RAIZ / "assets"
WEB = RAIZ / "web"
DB = RAIZ / "database" / "db2_demo.sqlite"
CATALOGO = RAIZ / "database" / "demo_data" / "org_catalogo_maestro.csv"
CAPITULOS = RAIZ / "database" / "demo_data" / "cie10_capitulos.csv"
RELACION = RAIZ / "database" / "demo_data" / "org_departamento_capitulo.csv"

# ---------------------------------------------------------------- datos ficticios
MODULOS = [
    {"prioridad": "P0", "modulo": "Usuarios y seguridad", "estado": "sin iniciar"},
    {"prioridad": "P0", "modulo": "Documentacion sanitaria", "estado": "sin iniciar"},
    {"prioridad": "P1", "modulo": "CIE-10-ES", "estado": "sin iniciar"},
    {"prioridad": "P1", "modulo": "Admision y episodios (propuesto en auditoria)", "estado": "sin iniciar"},
    {"prioridad": "P1", "modulo": "Expedientes", "estado": "sin iniciar"},
    {"prioridad": "P1", "modulo": "Integracion DB2", "estado": "sin iniciar"},
    {"prioridad": "P2", "modulo": "Indicadores y cuadros de mando", "estado": "sin iniciar"},
    {"prioridad": "P3", "modulo": "Asistente inteligente", "estado": "sin iniciar"},
]

# ---------------------------------------------------------------- utilidades
def db():
    """Conexion al Db2 DEMO simulado (SQLite). Se genera con backend/generators/datos_demo.py"""
    if not DB.exists():
        return None
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con


def resumen_demo():
    con = db()
    if con is None:
        return None
    q = lambda sql, *a: con.execute(sql, a).fetchall()
    n = lambda t: q("SELECT COUNT(*) c FROM %s" % t)[0]["c"]
    est = {r["estado"]: r["c"] for r in q("SELECT estado, COUNT(*) c FROM HDI_CLI_DIAGNOSTICOS GROUP BY estado")}
    mens = [dict(r) for r in q("SELECT mes, SUM(episodios) episodios, SUM(documentos) documentos FROM HDI_IND_MENSUALES GROUP BY mes ORDER BY mes")]
    nombres = {f["codigo"]: f["nombre"] for f in leer_csv(CATALOGO)}
    dep = [{"departamento": nombres.get(r["departamento"], r["departamento"]), "c": r["c"]}
           for r in q("SELECT departamento, COUNT(*) c FROM HDI_CLI_EPISODIOS GROUP BY departamento ORDER BY c DESC LIMIT 6")]
    ctl = {r["clave"]: r["valor"] for r in q("SELECT * FROM HDI_DEM_CONTROL")}
    out = {"totales": {"pacientes": n("HDI_CLI_PACIENTES"), "episodios": n("HDI_CLI_EPISODIOS"), "codificaciones": n("HDI_CLI_DIAGNOSTICOS"),
           "documentos": n("HDI_DOC_DOCUMENTOS"), "expedientes": n("HDI_EXP_EXPEDIENTES"), "solicitudes": n("HDI_EXP_SOLICITUDES")},
           "codificacion": est, "mensual": mens, "por_departamento": dep, "control": ctl}
    con.close()
    return out


def episodios_demo(q):
    con = db()
    if con is None:
        return []
    est = q.get("estado", [""])[0]
    txt = q.get("q", [""])[0].strip()
    sql = ("SELECT d.id, e.codigo episodio, p.codigo paciente, e.departamento, d.codigo_cie, d.descripcion, d.confianza, d.estado, e.fecha_inicio "
           "FROM HDI_CLI_DIAGNOSTICOS d JOIN HDI_CLI_EPISODIOS e ON e.id=d.episodio_id JOIN HDI_CLI_PACIENTES p ON p.id=e.paciente_id WHERE 1=1")
    a = []
    if est:
        sql += " AND d.estado=?"; a.append(est)
    if txt:
        sql += " AND (d.codigo_cie LIKE ? OR d.descripcion LIKE ? OR e.codigo LIKE ?)"; a += ["%" + txt + "%"] * 3
    sql += " ORDER BY d.confianza ASC, d.id LIMIT 40"
    nombres = {f["codigo"]: f["nombre"] for f in leer_csv(CATALOGO)}
    r = [dict(x) for x in con.execute(sql, a).fetchall()]
    for x in r:
        x["departamento"] = nombres.get(x["departamento"], x["departamento"])
    con.close()
    return r


def consulta(sql, a=()):
    con = db()
    if con is None:
        return []
    r = [dict(x) for x in con.execute(sql, a).fetchall()]
    con.close()
    return r


def nombres_dep():
    return {f["codigo"]: f["nombre"] for f in leer_csv(CATALOGO)}



ICONOS = {
 "panel": '<rect x="3" y="3" width="7" height="9" rx="1"/><rect x="14" y="3" width="7" height="5" rx="1"/><rect x="14" y="12" width="7" height="9" rx="1"/><rect x="3" y="16" width="7" height="5" rx="1"/>',
 "admision": '<path d="M2 20v-8a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v8"/><path d="M2 17h20"/><path d="M6 10V7a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v3"/>',
 "documentos": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M9 13h6M9 17h6"/>',
 "academy": '<path d="M22 10 12 5 2 10l10 5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/>',
 "wiki": '<path d="M2 4h6a4 4 0 0 1 4 4v12a3 3 0 0 0-3-3H2z"/><path d="M22 4h-6a4 4 0 0 0-4 4v12a3 3 0 0 1 3-3h7z"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2 20a7 7 0 0 1 14 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M22 20a7 7 0 0 0-4-6.3"/>',
 "actividad": '<path d="M3 12h4l3-8 4 16 3-8h4"/>',
 "carpeta": '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
 "check": '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
 "casa": '<path d="m3 11 9-8 9 8"/><path d="M5 10v10h14V10"/>',
 "libro": '<path d="M4 4h12a3 3 0 0 1 3 3v13H7a3 3 0 0 1-3-3z"/><path d="M4 17a3 3 0 0 1 3-3h12"/>',
}


def ic(nombre, size=20):
    return '<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (size, size, ICONOS[nombre])


MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]


def svg_linea(mensual):
    """Grafico de area (episodios) + linea (documentos) a 24 meses, con cuadricula y tooltips."""
    W, H, ml, mr, mt, mb = 640, 240, 42, 14, 14, 30
    n = len(mensual)
    top = (max(max(m["episodios"], m["documentos"]) for m in mensual) // 50 + 1) * 50
    x = lambda i: ml + i * (W - ml - mr) / (n - 1)
    y = lambda v: mt + (H - mt - mb) * (1 - v / top)
    g = []
    for k in range(5):
        v = top * k / 4
        g.append('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="currentColor" opacity=".12"/><text x="%d" y="%.1f" font-size="11" fill="currentColor" opacity=".6" text-anchor="end">%d</text>' % (ml, W - mr, y(v), y(v), ml - 8, y(v) + 4, v))
    ep = " ".join("%s%.1f,%.1f" % ("M" if i == 0 else "L", x(i), y(m["episodios"])) for i, m in enumerate(mensual))
    dc = " ".join("%s%.1f,%.1f" % ("M" if i == 0 else "L", x(i), y(m["documentos"])) for i, m in enumerate(mensual))
    area = ep + " L%.1f,%.1f L%.1f,%.1f Z" % (x(n - 1), y(0), x(0), y(0))
    pts = "".join('<circle cx="%.1f" cy="%.1f" r="4" fill="#00B8A9" stroke="#fff" stroke-width="2"><title>%s: %d episodios, %d documentos</title></circle>' % (
        x(i), y(m["episodios"]), m["mes"], m["episodios"], m["documentos"]) for i, m in enumerate(mensual))
    lab = "".join('<text x="%.1f" y="%d" font-size="11" fill="currentColor" opacity=".6" text-anchor="middle">%s %s</text>' % (
        x(i), H - 8, MESES[int(m["mes"][5:7]) - 1], m["mes"][2:4]) for i, m in enumerate(mensual) if i % 4 == 0)
    return ('<svg viewBox="0 0 %d %d" width="100%%" role="img" aria-label="Actividad mensual de episodios y documentos"><defs><linearGradient id="ga" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="#00B8A9" stop-opacity=".45"/><stop offset="1" stop-color="#00B8A9" stop-opacity="0"/></linearGradient></defs>%s'
            '<path d="%s" fill="url(#ga)"/><path d="%s" fill="none" stroke="#00B8A9" stroke-width="2.5" stroke-linejoin="round"/>'
            '<path d="%s" fill="none" stroke="#5B3FBF" stroke-width="2.5" stroke-dasharray="5 4" stroke-linejoin="round"/>%s%s</svg>') % (W, H, "".join(g), area, ep, dc, pts, lab)


def svg_anillo(items, centro, sub, size=150):
    """Grafico de anillo. items = [(etiqueta, valor, color)]"""
    tot = sum(v for _, v, _ in items) or 1
    r, c, acum, seg = 54, 2 * 3.14159265 * 54, 0, []
    for et, v, col in items:
        ln = c * v / tot
        seg.append('<circle cx="70" cy="70" r="%d" fill="none" stroke="%s" stroke-width="18" stroke-dasharray="%.2f %.2f" stroke-dashoffset="%.2f" transform="rotate(-90 70 70)"><title>%s: %d</title></circle>' % (r, col, max(ln - 2, 0), c - max(ln - 2, 0), -acum, esc(et), v))
        acum += ln
    leyenda = "".join('<li style="list-style:none;display:flex;align-items:center;gap:8px;font-size:13px;margin:3px 0"><i style="width:10px;height:10px;border-radius:50%%;background:%s;display:inline-block"></i>%s <b style="margin-left:auto">%d</b></li>' % (col, esc(et), v) for et, v, col in items)
    return ('<div style="display:flex;align-items:center;gap:18px;flex-wrap:wrap"><svg viewBox="0 0 140 140" width="%d" height="%d" role="img" aria-label="%s">%s'
            '<text x="70" y="70" text-anchor="middle" font-size="22" font-weight="800" fill="currentColor">%s</text><text x="70" y="88" text-anchor="middle" font-size="9" fill="currentColor" opacity=".6">%s</text></svg>'
            '<ul style="margin:0;padding:0;flex:1;min-width:130px">%s</ul></div>') % (size, size, esc(sub), "".join(seg), esc(centro), esc(sub), leyenda)


def barras_h(filas):
    mx = max(v for _, v in filas) or 1
    return "".join('<div style="margin:9px 0"><div style="display:flex;justify-content:space-between;font-size:13px"><span>%s</span><b>%d</b></div>'
                   '<div style="height:10px;background:var(--bd);border-radius:99px;overflow:hidden"><div style="width:%d%%;height:100%%;border-radius:99px;background:linear-gradient(90deg,#00B8A9,#2A7ABF,#5B3FBF)"></div></div></div>' % (
                       esc(n), v, round(100 * v / mx)) for n, v in filas)


def card_grafico(titulo, sub, interior):
    return "<div class='card'><h3 style='margin:0;font-size:18px'>%s</h3><p style='margin:2px 0 8px;color:var(--mut);font-size:13px'>%s</p>%s</div>" % (titulo, sub, interior)



def leer_csv(ruta):
    if not ruta.exists():
        return []
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def cargar_inventario():
    return leer_csv(INVENTARIO)


def arbol_catalogo():
    """Niveles -> departamentos -> unidades, desde database/demo_data/org_catalogo_maestro.csv"""
    filas = leer_csv(CATALOGO)
    niveles = {f["codigo"]: dict(f, departamentos=[]) for f in filas if f["tipo"] == "nivel_asistencial"}
    deps = {}
    for f in filas:
        if f["tipo"] == "departamento":
            d = dict(f, unidades=[])
            deps[f["codigo"]] = d
            niveles[f["codigo_padre"]]["departamentos"].append(d)
    for f in filas:
        if f["tipo"] == "unidad":
            deps[f["codigo_padre"]]["unidades"].append(f)
    return list(niveles.values())


def esc(s):
    return html.escape(str(s), quote=True)


def inline(t):
    t = esc(t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*([^*\n]+)\*", r"<em>\1</em>", t)
    t = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", r'<img src="\2" alt="\1" style="max-height:90px;background:#fff;padding:6px;border-radius:6px">', t)
    t = re.sub(r"(?<!!)\[([^\]]+)\]\((https?://[^)\s]+|[^)\s]+)\)", r'<a href="\2">\1</a>', t)
    return t


def md_a_html(texto):
    """Conversor minimo de Markdown: titulos, tablas, listas, codigo, citas, negritas."""
    salida, lineas, i = [], texto.splitlines(), 0
    while i < len(lineas):
        l = lineas[i]
        if l.strip().startswith("```"):
            i += 1
            bloque = []
            while i < len(lineas) and not lineas[i].strip().startswith("```"):
                bloque.append(lineas[i])
                i += 1
            salida.append("<pre><code>%s</code></pre>" % esc("\n".join(bloque)))
            i += 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*)", l)
        if m:
            n = len(m.group(1))
            salida.append("<h%d>%s</h%d>" % (n, inline(m.group(2)), n))
            i += 1
            continue
        if l.strip() == "---":
            salida.append("<hr>")
            i += 1
            continue
        if l.lstrip().startswith("|") and i + 1 < len(lineas) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lineas[i + 1]):
            celdas = lambda s: [c.strip() for c in s.strip().strip("|").split("|")]
            cab = celdas(l)
            filas = []
            i += 2
            while i < len(lineas) and lineas[i].lstrip().startswith("|"):
                filas.append(celdas(lineas[i]))
                i += 1
            t = ["<div class='tabla'><table><thead><tr>"]
            t += ["<th>%s</th>" % inline(c) for c in cab]
            t.append("</tr></thead><tbody>")
            for f in filas:
                t.append("<tr>" + "".join("<td>%s</td>" % inline(c) for c in f) + "</tr>")
            t.append("</tbody></table></div>")
            salida.append("".join(t))
            continue
        if re.match(r"^\s*([-*]|\d+\.)\s+", l):
            ordenada = bool(re.match(r"^\s*\d+\.", l))
            items = []
            while i < len(lineas) and re.match(r"^\s*([-*]|\d+\.)\s+", lineas[i]):
                items.append(re.sub(r"^\s*([-*]|\d+\.)\s+", "", lineas[i]))
                i += 1
            tag = "ol" if ordenada else "ul"
            salida.append("<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % inline(x) for x in items), tag))
            continue
        if l.startswith(">"):
            salida.append("<blockquote>%s</blockquote>" % inline(l.lstrip("> ")))
            i += 1
            continue
        if l.strip() == "":
            i += 1
            continue
        parrafo = [l]
        i += 1
        while i < len(lineas) and lineas[i].strip() and not re.match(r"^(#|\||```|---|\s*([-*]|\d+\.)\s)", lineas[i]):
            parrafo.append(lineas[i])
            i += 1
        salida.append("<p>%s</p>" % inline(" ".join(parrafo)))
    return "\n".join(salida)


CSS = """
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;700;800&family=Fraunces:opsz,wght@9..144,700&display=swap');
:root{--bg:#F4F7FB;--fg:#102A2A;--mut:#5b6b7b;--bd:#E1EAF3;--ac:#0b6e8a;--card:#fff;--warn:#fff3d6;--warnfg:#7a5200}
@media (prefers-color-scheme:dark){:root{--bg:#0B2024;--fg:#EDFAF9;--mut:#A7C2C2;--bd:#2A4646;--ac:#5fd0c6;--card:#142F33;--warn:#3D3317;--warnfg:#f3d98b}}
*{box-sizing:border-box}body{margin:0;font:16px/1.55 'Plus Jakarta Sans',system-ui,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--fg)}
.sim{background:var(--warn);color:var(--warnfg);padding:6px 16px;font-size:13px;text-align:center}
header{display:flex;gap:22px;align-items:center;flex-wrap:wrap;padding:10px 20px;background:#fff;border-bottom:1px solid #d9dee5}
header img{height:46px;width:auto;display:block}header a{color:#0b6e8a;text-decoration:none;font-weight:500}
.hero{display:flex;align-items:center;gap:24px;flex-wrap:wrap;background:#fff;border:1px solid var(--bd);border-radius:12px;padding:18px 24px;margin-bottom:8px}.hero img{height:84px;width:auto}
details{border:1px solid var(--bd);border-radius:8px;margin:8px 0;padding:6px 12px;background:var(--card)}summary{cursor:pointer;font-weight:600}
main{max-width:1100px;margin:0 auto;padding:20px}
a{color:var(--ac)}h1,h2,h3{line-height:1.2;font-family:'Fraunces',Georgia,serif}
.tabla{overflow-x:auto;margin:12px 0}table{border-collapse:collapse;width:100%;font-size:14px}
th,td{border:1px solid var(--bd);padding:6px 9px;text-align:left;vertical-align:top}th{background:var(--card)}
pre{background:var(--card);padding:12px;border-radius:8px;overflow-x:auto}code{background:var(--card);padding:1px 5px;border-radius:4px;font-size:.92em}pre code{padding:0}
blockquote{border-left:4px solid var(--ac);margin:12px 0;padding:2px 14px;color:var(--mut)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px;margin:16px 0}
.card{background:var(--card);border:1px solid var(--bd);border-radius:22px;padding:18px;box-shadow:0 10px 28px rgba(15,45,80,.06)}.card h3{margin:0 0 6px}.card p{margin:0;color:var(--mut);font-size:14px}
.tag{display:inline-block;font-size:12px;border:1px solid var(--bd);border-radius:20px;padding:1px 9px;color:var(--mut)}
.kpi{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin:14px 0}.kpi b{display:block;font:700 30px 'Fraunces',serif;background:linear-gradient(90deg,#00B8A9,#5B3FBF);-webkit-background-clip:text;background-clip:text;color:transparent}.kpi span{font-size:13px;color:var(--mut)}
.bt{border:0;border-radius:99px;padding:6px 13px;font:700 12px inherit;cursor:pointer;color:#fff}.ok{background:#1FA47A}.no{background:#F05A6E}.es{border-radius:99px;padding:2px 10px;font-size:12px;font-weight:700}
.es.Pendiente{background:#FFF3D6;color:#7A5200}.es.Validado{background:#DDF5EA;color:#0E6B4C}.es.Rechazado{background:#FFE8EB;color:#A12A3C}
.bars{display:flex;align-items:flex-end;gap:4px;height:120px;margin-top:8px}.bars i{flex:1;background:linear-gradient(180deg,#2A7ABF,#00B8A9);border-radius:6px 6px 0 0;min-height:3px}
.pill{display:inline-block;background:#E7F7F5;color:#0E5A66;border-radius:99px;padding:2px 10px;font-size:12px;font-weight:700}

.app{display:grid;grid-template-columns:250px 1fr;min-height:calc(100vh - 31px)}
.side{background:linear-gradient(185deg,#0B3F4A,#0E5A66 55%,#2B2A6B);color:#DFF7F3;padding:18px 14px;position:sticky;top:0;height:100vh;display:flex;flex-direction:column;gap:4px;overflow-y:auto}
.side .br{display:flex;align-items:center;gap:12px;color:#fff;text-decoration:none;padding:4px 8px 18px}.side .br b{font:700 18px 'Fraunces',Georgia,serif;line-height:1.05}.side .br small{display:block;font:600 10px 'Plus Jakarta Sans',sans-serif;letter-spacing:.22em;opacity:.7;text-transform:uppercase}
.side a.n{display:flex;align-items:center;gap:12px;padding:11px 14px;border-radius:14px;color:#CDEBE8;text-decoration:none;font-weight:700;font-size:14px;transition:background .15s}
.side a.n:hover{background:rgba(255,255,255,.1)}.side a.n.on{background:rgba(255,255,255,.17);color:#fff;box-shadow:inset 3px 0 0 #00E0CF}
.side a.s{font-weight:500;font-size:13px;opacity:.85}.side .gap{flex:1}.side .perfil{display:flex;gap:8px;align-items:center;font-size:12px;opacity:.85;padding:8px 14px;border-top:1px solid rgba(255,255,255,.15)}
.side .pie{font-size:11px;opacity:.6;margin:6px 14px 0}.cont{padding:24px 30px 40px;min-width:0;max-width:1180px;width:100%}
.banner{background:linear-gradient(115deg,#0E5A66,#2A7ABF 60%,#5B3FBF);color:#fff;border-radius:28px;padding:26px 32px;display:flex;align-items:center;gap:24px;flex-wrap:wrap;box-shadow:0 18px 40px rgba(42,122,191,.25)}
.banner img{width:78px;height:78px;border-radius:22px;background:rgba(255,255,255,.14);padding:6px}.banner h1{margin:0;color:#fff;font-size:30px}.banner p{margin:4px 0 0;opacity:.88}
.banner .chip{display:inline-block;background:rgba(255,255,255,.18);border-radius:99px;padding:3px 12px;font-size:12px;font-weight:700;margin-right:6px}
.kp2{display:grid;grid-template-columns:repeat(auto-fit,minmax(168px,1fr));gap:14px;margin:18px 0}
.kc{display:flex;gap:14px;align-items:center}.kc .ib{width:46px;height:46px;border-radius:16px;display:grid;place-items:center;color:#fff;flex:none}
.kc b{display:block;font:700 28px 'Fraunces',Georgia,serif;line-height:1.1}.kc span{font-size:12.5px;color:var(--mut)}
.row2{display:grid;grid-template-columns:2fr 1fr;gap:14px;margin:14px 0}.row2b{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:14px 0}
.leg{display:flex;gap:16px;font-size:12.5px;color:var(--mut);margin:0 0 4px}.leg i{display:inline-block;width:18px;height:3px;border-radius:2px;vertical-align:middle;margin-right:6px}
.kpi{align-items:start}.card{transition:transform .15s,box-shadow .15s}.card:hover{box-shadow:0 16px 36px rgba(15,45,80,.1)}
@media(max-width:900px){.app{grid-template-columns:1fr}.side{position:static;height:auto;flex-direction:row;overflow-x:auto;padding:10px;gap:4px;align-items:center}.side .br{padding:0 8px}.side .br small,.side .gap,.side .perfil,.side .pie,.side a.s{display:none}.side a.n span{white-space:nowrap}.row2,.row2b{grid-template-columns:1fr}.cont{padding:16px}}
"""


def pagina_app(titulo, activa, perfil, cuerpo):
    nav = [("panel", "Panel", "/plataforma"), ("admision", "Admisión", "/plataforma/admision"), ("documentos", "Documentos", "/plataforma/documentos"),
           ("academy", "Academy", "/plataforma/academy"), ("wiki", "Wiki", "/plataforma/wiki")]
    enlaces = "".join('<a class="n%s" href="%s?perfil=%s">%s<span>%s</span></a>' % (" on" if k == activa else "", u, perfil, ic(k), n) for k, n, u in nav)
    return ("""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="/assets/marca/favicon.ico"><link rel="apple-touch-icon" href="/assets/marca/icono_180.png"><title>%s - HealthData</title><style>%s</style></head><body>
<div class="sim">SERVIDOR SIMULADO &middot; sin Oracle ni datos reales &middot; solo desarrollo y demostracion</div>
<div class="app"><aside class="side"><a href="/" class="br"><img src="/assets/marca/icono_64.png" alt="" width="40" height="40"><b>HealthData<small>Intelligence</small></b></a>%s
<span class="gap"></span><span class="perfil">%s %s</span>
<a class="n s" href="/">%s<span>Presentación</span></a><a class="n s" href="/docs/">%s<span>Documentación</span></a><a class="n s" href="/catalogo">%s<span>Catálogo</span></a>
<p class="pie">Licencia educativa limitada &middot; datos 100&nbsp;%% ficticios</p></aside>
<div class="cont">%s</div></div></body></html>""" % (esc(titulo), CSS, enlaces, ic("users", 16), perfil, ic("casa"), ic("libro"), ic("carpeta"), cuerpo)).replace("%%", "%").encode("utf-8")


def pagina(titulo, cuerpo):
    m = re.search(r"<!--APP:(\w+):([^>]*?)-->", cuerpo)
    if m:
        return pagina_app(titulo, m.group(1), m.group(2), cuerpo.replace(m.group(0), "", 1))
    return ("""<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" href="/assets/marca/favicon.ico"><link rel="apple-touch-icon" href="/assets/marca/icono_180.png"><title>%s - HealthData (simulado)</title>
<style>%s
</style></head><body>
<div class="sim">SERVIDOR SIMULADO &middot; sin Oracle ni datos reales &middot; solo desarrollo y demostracion</div>
<header><a href="/"><img src="/assets/marca/logotipo.png" alt="HealthData Intelligence"></a>
<a href="/">Inicio</a><a href="/plataforma">Plataforma</a><a href="/docs/">Documentacion</a><a href="/catalogo">Catalogo</a><a href="/biblioteca">Biblioteca</a>
<a href="/api/salud">API</a></header><main>%s</main></body></html>""" % (esc(titulo), CSS, cuerpo)).encode("utf-8")


# ---------------------------------------------------------------- paginas
def vista_inicio():
    inv = cargar_inventario()
    docs = sorted(p.name for p in DOCS.glob("*") if p.is_file()) if DOCS.exists() else []
    cuerpo = """<div class="hero"><img src="/assets/marca/icono_192.png" alt=""><div><h1 style="margin:0;color:#1d2733">HealthData Intelligence</h1><p style="margin:4px 0 0;color:#5b6877">Plataforma inteligente de informacion y gestion sanitaria</p></div></div>
<p>Entorno simulado de desarrollo. Aqui puede consultar la documentacion del proyecto,
explorar la biblioteca de conocimiento y probar endpoints ficticios.</p>
<div class="grid">
<div class="card"><h3>Intelligence</h3><p>Gestion interna: documentacion, expedientes, codificacion, indicadores.</p><p><span class="tag">en diseno</span></p></div>
<div class="card"><h3>Academy</h3><p>Formacion y practicas de los trabajadores con datos ficticios.</p><p><span class="tag">en diseno</span></p></div>
<div class="card"><h3>Patient</h3><p>Portal del paciente. Fuera de la v1.0 segun la auditoria.</p><p><span class="tag">aplazado</span></p></div>
</div>
<h2>Accesos</h2><ul>
<li><a href="/docs/">Documentacion del proyecto</a> (%d archivos)</li>
<li><a href="/catalogo">Catalogo maestro de organizacion</a> (niveles, departamentos, unidades)</li>
<li><a href="/biblioteca">Biblioteca de conocimiento</a> (%d registros)</li>
<li><a href="/api/salud">/api/salud</a> &middot; <a href="/api/biblioteca">/api/biblioteca</a> &middot;
<a href="/api/catalogo/niveles">/api/catalogo/niveles</a> &middot; <a href="/api/catalogo/capitulos">/api/catalogo/capitulos</a> &middot; <a href="/api/modulos">/api/modulos</a></li></ul>""" % (len(docs), len(inv))
    return pagina("Inicio", cuerpo)


def vista_plataforma(q):
    perfil = esc(q.get("perfil", ["Alumno"])[0])
    d = resumen_demo()
    if d is None:
        return pagina("Plataforma", "<h1>Plataforma</h1><p>Falta la base demo. Ejecute <code>python backend/generators/datos_demo.py</code>.</p>")
    t, c, ctl = d["totales"], d["codificacion"], d["control"]
    miles = lambda v: format(v, ",").replace(",", ".")
    grad = ["#00B8A9,#2A7ABF", "#2A7ABF,#5B3FBF", "#5B3FBF,#00B8A9", "#00B8A9,#5B3FBF", "#F2B233,#F05A6E"]
    kp = [("users", "Pacientes ficticios", t["pacientes"]), ("actividad", "Episodios", t["episodios"]), ("documentos", "Documentos", t["documentos"]),
          ("carpeta", "Expedientes", t["expedientes"]), ("check", "Codificaciones por validar", c.get("Pendiente", 0))]
    kpi = "".join("<div class='card kc'><div class='ib' style='background:linear-gradient(135deg,%s)'>%s</div><div><b>%s</b><span>%s</span></div></div>" % (grad[i], ic(ic_, 22), miles(v), esc(k))
                  for i, (ic_, k, v) in enumerate(kp))
    tipos = consulta("SELECT tipo, COUNT(*) c FROM HDI_CLI_EPISODIOS GROUP BY tipo ORDER BY c DESC")
    col_t = {"consulta": "#2A7ABF", "ingreso": "#5B3FBF", "urgencias": "#F05A6E"}
    leyenda = "<p class='leg'><span><i style='background:#00B8A9'></i>Episodios</span><span><i style='background:#5B3FBF'></i>Documentos</span></p>"
    cuerpo = tabs("panel", perfil) + """<div class="banner"><img src="/assets/marca/icono_192.png" alt=""><div><h1>Hola, perfil %s</h1>
<p>Entorno de demostración y entrenamiento de documentación sanitaria</p><p style="margin-top:10px"><span class="chip">Db2 HDIDEMO (simulado)</span><span class="chip">Datos 100%% ficticios</span><span class="chip">%s</span></p></div></div>
<div class="kp2">%s</div>
<div class="row2">%s%s</div>
<div class="row2b">%s%s</div>
<h2 style="margin-top:26px">Cola de codificación</h2>
<p style="color:var(--mut)">La propuesta es orientativa: el profesional valida o rechaza. Clasificación: <strong>%s</strong>.</p>
<p><select id="fe" style="padding:9px;border-radius:12px"><option value="Pendiente">Pendientes</option><option value="">Todas</option><option>Validado</option><option>Rechazado</option></select>
<input id="fq" placeholder="Buscar código o descripción" style="padding:9px;border-radius:12px;width:260px"></p>
<div class="tabla"><table><thead><tr><th>Episodio</th><th>Departamento</th><th>Código</th><th>Descripción</th><th>Confianza</th><th>Estado</th><th>Acción</th></tr></thead><tbody id="tb"></tbody></table></div>
<p style="font-size:13px;color:var(--mut)">Base: %s &middot; semilla %s &middot; esquema %s. Los cambios solo afectan a esta copia de entrenamiento.</p>
""" % (perfil, esc(VERSION_CIE), kpi,
       card_grafico("Actividad mensual", "24 meses, todos los centros. Pase el cursor por un punto.", leyenda + svg_linea(d["mensual"])),
       card_grafico("Codificaciones", "Estado de las propuestas", svg_anillo([("Pendiente", c.get("Pendiente", 0), "#F2B233"), ("Validado", c.get("Validado", 0), "#1FA47A"), ("Rechazado", c.get("Rechazado", 0), "#F05A6E")], miles(t["codificaciones"]), "propuestas", 130)),
       card_grafico("Departamentos con más episodios", "Top 6 de la demo", barras_h([(x["departamento"], x["c"]) for x in d["por_departamento"]])),
       card_grafico("Tipo de episodio", "Consultas, ingresos y urgencias", svg_anillo([(x["tipo"].capitalize(), x["c"], col_t.get(x["tipo"], "#999")) for x in tipos], miles(t["episodios"]), "episodios", 130)),
       esc(VERSION_CIE), esc(ctl.get("motor", "")), esc(ctl.get("semilla", "")), esc(ctl.get("esquema", ""))) + """<script>
const $=s=>document.querySelector(s);
async function carga(){const u='/api/demo/episodios?estado='+encodeURIComponent($('#fe').value)+'&q='+encodeURIComponent($('#fq').value);
 const r=await (await fetch(u)).json();
 $('#tb').innerHTML=r.map(x=>`<tr><td>${x.episodio}</td><td>${x.departamento}</td><td><b>${x.codigo_cie}</b></td><td>${x.descripcion}</td><td>${x.confianza}%</td><td><span class="es ${x.estado}">${x.estado}</span></td>
 <td>${x.estado==='Pendiente'?`<button class="bt ok" onclick="act(${x.id},'Validado')">Validar</button> <button class="bt no" onclick="act(${x.id},'Rechazado')">Rechazar</button>`:'&mdash;'}</td></tr>`).join('')||'<tr><td colspan=7>Sin resultados</td></tr>'}
async function act(id,estado){await fetch('/api/demo/codificacion',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({id,estado})});carga()}
$('#fe').onchange=carga;$('#fq').oninput=carga;carga();
</script>"""
    return pagina("Plataforma", cuerpo)


def tabs(activa, perfil):
    return "<!--APP:%s:%s-->" % (activa, perfil)


def vista_admision(q):
    perfil = esc(q.get("perfil", ["Alumno"])[0])
    cam = {r["estado"]: r["c"] for r in consulta("SELECT estado, COUNT(*) c FROM HDI_ORG_CAMAS GROUP BY estado")}
    col = {"Ocupada": ("#EDEAFF", "#5B3FBF"), "Libre": ("#DDF5EA", "#1FA47A"), "Limpieza": ("#FFF3D6", "#9A6500")}
    camas = "".join("<div style='background:%s;color:%s;border-radius:14px;padding:8px 6px;text-align:center;font-size:12px;font-weight:700' title='Planta %d'>%s<br>%s</div>" % (
        col[c["estado"]][0], col[c["estado"]][1], c["planta"], esc(c["codigo"]), esc(c["estado"])) for c in consulta("SELECT * FROM HDI_ORG_CAMAS ORDER BY id"))
    kp = "".join("<div class='card'><b>%d</b><span>%s</span></div>" % (cam.get(e, 0), {"Ocupada": "Camas ocupadas", "Libre": "Camas libres", "Limpieza": "Camas en limpieza"}[e]) for e in ("Ocupada", "Libre", "Limpieza"))
    kp += "<div class='card' style='grid-column:span 2'>" + svg_anillo([("Ocupadas", cam.get("Ocupada", 0), "#5B3FBF"), ("Libres", cam.get("Libre", 0), "#1FA47A"), ("Limpieza", cam.get("Limpieza", 0), "#F2B233")], str(sum(cam.values())), "camas", 110) + "</div>"
    cuerpo = tabs("admision", perfil) + """<h1>Admisión y episodios</h1><div class="kpi">%s</div>
<div class="card"><h2 style="margin:0 0 10px">Mapa de camas</h2><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(86px,1fr));gap:8px">%s</div></div>
<h2>Nuevo episodio (demo)</h2>
<div class="card"><p style="margin-top:0;color:var(--mut)">Crea un episodio ficticio para un paciente de la demo. Se guarda solo en la copia de entrenamiento.</p>
<p><input id="np" placeholder="PAC-DEMO-00001" style="padding:9px;border-radius:12px"> <select id="nd" style="padding:9px;border-radius:12px">%s</select>
<select id="nt" style="padding:9px;border-radius:12px"><option>consulta</option><option>ingreso</option><option>urgencias</option></select>
<button class="bt ok" style="padding:9px 18px;font-size:13px" onclick="crea()">Crear episodio</button> <span id="nm" style="font-size:13px"></span></p></div>
<h2>Últimos episodios</h2><p><select id="ft" style="padding:8px;border-radius:12px"><option value="">Todos</option><option>consulta</option><option>ingreso</option><option>urgencias</option></select></p>
<div class="tabla"><table><thead><tr><th>Episodio</th><th>Paciente</th><th>Departamento</th><th>Tipo</th><th>Fecha</th><th>Cama</th></tr></thead><tbody id="tb"></tbody></table></div>
<script>
const $=s=>document.querySelector(s);
async function carga(){const r=await (await fetch('/api/demo/episodios_lista?tipo='+encodeURIComponent($('#ft').value))).json();
$('#tb').innerHTML=r.map(x=>`<tr><td>${x.codigo}</td><td>${x.paciente}</td><td>${x.departamento}</td><td>${x.tipo}</td><td>${x.fecha_inicio}</td><td>${x.cama_id||'&mdash;'}</td></tr>`).join('')}
async function crea(){const r=await fetch('/api/demo/episodio',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({paciente:$('#np').value.trim(),departamento:$('#nd').value,tipo:$('#nt').value})});const d=await r.json();
$('#nm').textContent=r.ok?'Creado '+d.codigo:(d.error||'Error');if(r.ok)carga()}
$('#ft').onchange=carga;carga();
</script>""" % (kp, camas, "".join("<option value='%s'>%s</option>" % (esc(k), esc(v)) for k, v in sorted(nombres_dep().items(), key=lambda x: x[1]) if len(k.split(".")) in (2, 3) and k.split(".")[0] in ("AP", "AE") and (k.startswith("AP.") and k.count(".") == 1 or k.startswith("AE.") and k.count(".") == 2)))
    return pagina("Admisión", cuerpo)


def vista_documentos(q):
    perfil = esc(q.get("perfil", ["Alumno"])[0])
    est = {r["estado"]: r["c"] for r in consulta("SELECT estado, COUNT(*) c FROM HDI_DOC_DOCUMENTOS GROUP BY estado")}
    kp = "".join("<div class='card'><b>%d</b><span>%s</span></div>" % (est.get(e, 0), e) for e in ("Validado", "En revisión", "Obsoleto"))
    tipos = "".join("<option>%s</option>" % esc(r["tipo"]) for r in consulta("SELECT DISTINCT tipo FROM HDI_DOC_DOCUMENTOS ORDER BY tipo"))
    kp += "<div class='card' style='grid-column:span 2'>" + svg_anillo([("Validado", est.get("Validado", 0), "#1FA47A"), ("En revisión", est.get("En revisión", 0), "#F2B233"), ("Obsoleto", est.get("Obsoleto", 0), "#F05A6E")], str(sum(est.values())), "documentos", 110) + "</div>"
    cuerpo = tabs("documentos", perfil) + """<h1>Gestión documental</h1><div class="kpi">%s</div>
<p><select id="fe" style="padding:8px;border-radius:12px"><option value="En revisión">En revisión</option><option value="">Todos</option><option>Validado</option><option>Obsoleto</option></select>
<select id="ft" style="padding:8px;border-radius:12px"><option value="">Todos los tipos</option>%s</select></p>
<div class="tabla"><table><thead><tr><th>Documento</th><th>Episodio</th><th>Tipo</th><th>Versión</th><th>Fecha</th><th>Estado</th><th>Acción</th></tr></thead><tbody id="tb"></tbody></table></div>
<script>
const $=s=>document.querySelector(s);
async function carga(){const r=await (await fetch('/api/demo/documentos?estado='+encodeURIComponent($('#fe').value)+'&tipo='+encodeURIComponent($('#ft').value))).json();
$('#tb').innerHTML=r.map(x=>`<tr><td>${x.codigo}</td><td>${x.episodio}</td><td>${x.tipo}</td><td>v${x.version}</td><td>${x.fecha}</td><td><span class="es ${x.estado==='Validado'?'Validado':x.estado==='Obsoleto'?'Rechazado':'Pendiente'}">${x.estado}</span></td>
<td>${x.estado==='En revisión'?`<button class="bt ok" onclick="act(${x.id},'Validado')">Validar</button> <button class="bt no" onclick="act(${x.id},'Obsoleto')">Obsoleto</button>`:'&mdash;'}</td></tr>`).join('')||'<tr><td colspan=7>Sin resultados</td></tr>'}
async function act(id,estado){await fetch('/api/demo/documento',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({id,estado})});carga()}
$('#fe').onchange=carga;$('#ft').onchange=carga;carga();
</script>""" % (kp, tipos)
    return pagina("Documentos", cuerpo)


def vista_academy(q):
    perfil = q.get("perfil", ["Alumno"])[0]
    if perfil not in ("Alumno", "Docente", "Administrador"):
        perfil = "Alumno"
    docente = perfil in ("Docente", "Administrador")
    ex = academia.ejercicios(solucion=docente)
    hechos = academia.progreso(perfil)
    nombres = {c[0]: c[1] for c in academia.CURSOS}
    filas = "".join("<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (
        esc(c[0]), esc(c[1]), esc(c[2]), esc(c[3]), ("%d ejercicios" % sum(1 for e in ex if e["curso"] == c[0])) if any(e["curso"] == c[0] for e in ex) else "En preparación")
        for c in academia.CURSOS)
    cuerpo = tabs("academy", esc(perfil)) + """<h1>Academy</h1>
<p style="color:var(--mut)">Prácticas autocorregidas con los datos ficticios de la demo. Perfil: <b>%s</b>. El perfil es solo de demostración, no es seguridad.</p>
<div class="kpi"><div class="card"><b id="sup">%d / %d</b><span>Ejercicios superados</span></div></div>
<h2>Catálogo de cursos</h2><div class="tabla"><table><thead><tr><th>Código</th><th>Curso</th><th>Destinatarios</th><th>Material</th><th>Práctica</th></tr></thead><tbody>%s</tbody></table></div>
<p style="font-size:13px;color:var(--mut)">«Por redactar» significa que aún no hay contenido del curso. Las prácticas disponibles son contenido propio del proyecto sobre datos ficticios.</p>
<h2>Prácticas</h2><div id="ej"></div>
%s
<script>
const $=s=>document.querySelector(s), perfil=%s, hechos=new Set(%s), total=%d;
fetch('/api/academy/ejercicios?perfil='+encodeURIComponent(perfil)).then(r=>r.json()).then(ex=>{
 const cursos=%s; let h='';
 for(const c of Object.keys(cursos)){const l=ex.filter(e=>e.curso===c); if(!l.length) continue;
  h+=`<h3>${c} · ${cursos[c]}</h3>`+l.map(e=>`<div class="card" style="margin:10px 0" id="e${e.id}"><p style="margin:0 0 8px"><b>${e.id}.</b> ${e.enunciado} ${hechos.has(e.id)?'<span class="es Validado">Superado</span>':''}</p>
  ${e.tipo==='opcion'?e.opciones.map((o,i)=>`<label style="display:block;margin:4px 0"><input type="radio" name="r${e.id}" value="${i}"> ${o}</label>`).join(''):`<input type="number" id="n${e.id}" style="padding:8px;border-radius:12px;width:140px">`}
  <p style="margin:8px 0 0"><button class="bt ok" style="padding:8px 18px" onclick="resp('${e.id}','${e.tipo}')">Comprobar</button> <span id="f${e.id}" style="font-size:14px"></span></p>
  ${e.solucion?`<details><summary>Solución (docente)</summary><p style="font-size:14px">${e.solucion.replace(/</g,'&lt;')}</p></details>`:''}</div>`).join('');}
 $('#ej').innerHTML=h; window.EX=ex;});
async function resp(id,tipo){const e=window.EX.find(x=>x.id===id); let v;
 if(tipo==='opcion'){const s=document.querySelector(`input[name=r${id}]:checked`); if(!s){$('#f'+id).textContent='Elige una opción.';return} v=e.opciones[+s.value]} else {v=$('#n'+id).value; if(v===''){$('#f'+id).textContent='Escribe un número.';return}}
 const d=await (await fetch('/api/academy/responder',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({perfil,ejercicio:id,respuesta:v})})).json();
 $('#f'+id).innerHTML=(d.correcto?'✅ <b>Correcto.</b> ':'❌ <b>No es correcto.</b> ')+d.explicacion.replace(/</g,'&lt;'); if(d.correcto){hechos.add(id);$('#sup').textContent=hechos.size+' / '+total}}
</script>%s""" % (esc(perfil), len(hechos), len(ex), filas,
        ("<h2>Resultados del grupo</h2><div class='tabla'><table><thead><tr><th>Ejercicio</th><th>Intentos</th><th>Aciertos</th></tr></thead><tbody>%s</tbody></table></div>" % (
            "".join("<tr><td>%s</td><td>%d</td><td>%d</td></tr>" % (esc(r["ejercicio"]), r["intentos"], r["aciertos"] or 0) for r in academia.resultados()) or "<tr><td colspan=3>Sin intentos todavía</td></tr>")) if docente else "",
        json.dumps(perfil), json.dumps(sorted(hechos)), len(ex), json.dumps({c: nombres[c] for c in ("HDA-005", "HDA-006", "HDA-008")}, ensure_ascii=False), "")
    return pagina("Academy", cuerpo)


def vista_wiki(q):
    perfil = esc(q.get("perfil", ["Alumno"])[0])
    cuerpo = tabs("wiki", perfil) + """<h1>Wiki de consulta</h1>
<p style="color:var(--mut)">Busca códigos CIE-10-ES, capítulos, departamentos y unidades. Solo muestra contenido verificado del proyecto. Las fuentes de la biblioteca aparecen <b>sin su contenido</b> y como «pendiente de validar».</p>
<p><input id="q" placeholder="Prueba: diabetes, cardiología, asma, I10…" style="padding:11px;border-radius:14px;width:min(100%,420px)" autofocus></p>
<div id="res"><p style="color:var(--mut)">Escribe al menos 2 letras.</p></div>
<script>
const $=s=>document.querySelector(s), e=t=>String(t).replace(/</g,'&lt;');
const sec=(t,l)=>l.length?`<h2>${t} <span class="pill">${l.length}</span></h2>`+`<div class="tabla"><table><tbody>${l.join('')}</tbody></table></div>`:'';
let tm; $('#q').oninput=()=>{clearTimeout(tm);tm=setTimeout(async()=>{const q=$('#q').value.trim(); if(q.length<2){$('#res').innerHTML='<p style="color:var(--mut)">Escribe al menos 2 letras.</p>';return}
 const d=await (await fetch('/api/wiki?q='+encodeURIComponent(q))).json(); if(!d||!d.codigos){return}
 const html=sec('Códigos CIE-10-ES',d.codigos.map(c=>`<tr><td><b>${e(c.codigo)}</b></td><td>${e(c.descripcion)}</td></tr>`))+
  sec('Capítulos',d.capitulos.map(c=>`<tr><td>${e(c.capitulo)}</td><td>${e(c.titulo_oficial)}</td><td>${e(c.rango_codigos)}</td></tr>`))+
  sec('Departamentos y unidades',d.departamentos.map(c=>`<tr><td>${e(c.codigo)}</td><td>${e(c.nombre)}</td><td>${c.tipo==='unidad'?'Unidad de '+e(c.padre):'Departamento'}</td></tr>`))+
  sec('Fuentes de la biblioteca (pendientes de validar)',d.fuentes.map(c=>`<tr><td>${e(c.id)}</td><td>${e(c.archivo)}</td><td>${e(c.asignatura)}</td><td><span class="es Pendiente">${e(c.estado)}</span></td></tr>`));
 $('#res').innerHTML=html||'<p>Sin resultados.</p>'},250)};
</script>"""
    return pagina("Wiki", cuerpo)


def vista_docs_indice():
    items = []
    for p in sorted(DOCS.glob("*")):
        if p.is_file():
            titulo = ""
            if p.suffix.lower() == ".md":
                for linea in p.read_text(encoding="utf-8").splitlines():
                    if linea.startswith("# "):
                        titulo = " &mdash; " + esc(linea[2:].strip())
                        break
            items.append("<li><a href='/docs/%s'>%s</a>%s</li>" % (esc(p.name), esc(p.name), titulo))
    return pagina("Documentacion", "<h1>Documentacion</h1><ul>%s</ul>" % "".join(items))


def vista_doc(nombre):
    ruta = (DOCS / nombre).resolve()
    if DOCS.resolve() not in ruta.parents or not ruta.is_file():
        return None
    if ruta.suffix.lower() == ".md":
        return pagina(nombre, md_a_html(ruta.read_text(encoding="utf-8")))
    if ruta.suffix.lower() == ".csv":
        return vista_biblioteca({})
    return pagina(nombre, "<pre>%s</pre>" % esc(ruta.read_text(encoding="utf-8", errors="replace")))


def vista_biblioteca(q):
    inv = cargar_inventario()
    prio = q.get("prioridad", [""])[0]
    texto = q.get("q", [""])[0].lower()
    sel = [r for r in inv if (not prio or r["prioridad"] == prio)
           and (not texto or texto in (r["ruta_original"] + r["asignatura"] + r["observaciones"]).lower())]
    filtros = " ".join("<a href='/biblioteca?prioridad=%s'>%s</a>" % (p, p) for p in ["P0", "P1", "P2", "P3", "Fuera"])
    filas = "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (
        esc(r["id"]), esc(r["asignatura"]), esc(r["ruta_original"].split("/")[-1]), esc(r["modulo_hdi"]),
        esc(r["prioridad"]), esc(r["observaciones"])) for r in sel[:500])
    cuerpo = """<h1>Biblioteca de conocimiento</h1>
<p>%d de %d registros. Filtrar: <a href="/biblioteca">todos</a> %s</p>
<form method="get"><input name="q" placeholder="buscar..." value="%s" style="padding:6px;width:260px">
<button>Buscar</button></form>
<div class="tabla"><table><thead><tr><th>ID</th><th>Asignatura</th><th>Archivo</th><th>Modulo HDI</th><th>Prio.</th><th>Observaciones</th></tr></thead>
<tbody>%s</tbody></table></div>""" % (len(sel), len(inv), filtros, esc(texto), filas)
    return pagina("Biblioteca", cuerpo)


def vista_catalogo():
    partes = ["<h1>Catalogo maestro de organizacion</h1>",
              "<p>Fuente: <code>database/demo_data/org_catalogo_maestro.csv</code>. Las filas con estado "
              "<em>pendiente_confirmacion</em> proceden de la auditoria y requieren confirmacion.</p>"]
    for n in arbol_catalogo():
        partes.append("<h2>%s <span class='tag'>%d departamentos</span></h2>" % (esc(n["nombre"]), len(n["departamentos"])))
        for d in n["departamentos"]:
            marca = " <span class='tag'>pendiente de confirmar</span>" if d["estado"] == "pendiente_confirmacion" else ""
            uni = "".join("<li>%s</li>" % esc(u["nombre"]) for u in d["unidades"])
            partes.append("<details><summary>%s &middot; %s%s</summary><ul>%s</ul></details>" % (
                esc(d["codigo"]), esc(d["nombre"]), marca, uni or "<li>sin unidades definidas</li>"))
    caps = leer_csv(CAPITULOS)
    partes.append("<h2>Capitulos CIE-10-ES (6.ª ed. 2026)</h2><div class='tabla'><table><thead><tr><th>Cap.</th><th>Titulo oficial</th><th>Rango</th></tr></thead><tbody>")
    partes += ["<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % (esc(c["capitulo"]), esc(c["titulo_oficial"]), esc(c["rango_codigos"])) for c in caps]
    partes.append("</tbody></table></div>")
    return pagina("Catalogo", "".join(partes))


def servir_asset(ruta):
    rel = ruta[len("/assets/"):]
    f = (ASSETS / rel).resolve()
    if ASSETS.resolve() not in f.parents or not f.is_file():
        return None
    return f.read_bytes(), (mimetypes.guess_type(str(f))[0] or "application/octet-stream")


# ---------------------------------------------------------------- API simulada
def api(ruta):
    if ruta == "/api/salud":
        return {"estado": "ok", "modo": "simulado", "hora": datetime.now().isoformat(timespec="seconds"),
                "base_de_datos": "no conectada (simulacion)", "datos_reales": False}
    if ruta == "/api/demo/resumen":
        return resumen_demo()
    if ruta == "/api/biblioteca":
        return cargar_inventario()
    if ruta == "/api/catalogo/niveles":
        return arbol_catalogo()
    if ruta == "/api/catalogo/capitulos":
        return leer_csv(CAPITULOS)
    if ruta == "/api/catalogo/relacion":
        return leer_csv(RELACION)
    if ruta == "/api/modulos":
        return MODULOS
    return None


class Manejador(BaseHTTPRequestHandler):
    server_version = "HDI-Simulado/1.0"

    def _enviar(self, codigo, cuerpo, tipo):
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(cuerpo)))
        self.send_header("X-Entorno", "simulado")
        self.end_headers()
        self.wfile.write(cuerpo)

    def do_GET(self):
        u = urlparse(self.path)
        ruta, q = unquote(u.path), parse_qs(u.query)
        if ruta.startswith("/api/demo/episodios"):
            return self._enviar(200, json.dumps(episodios_demo(q), ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")
        if ruta == "/api/wiki":
            return self._enviar(200, json.dumps(academia.buscar_wiki(q.get("q", [""])[0]), ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")
        if ruta == "/api/academy/ejercicios":
            doc = q.get("perfil", ["Alumno"])[0] in ("Docente", "Administrador")
            return self._enviar(200, json.dumps(academia.ejercicios(solucion=doc), ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")
        if ruta == "/api/academy/resultados":
            return self._enviar(200, json.dumps(academia.resultados()).encode("utf-8"), "application/json; charset=utf-8")
        if ruta == "/api/demo/episodios_lista":
            t = q.get("tipo", [""])[0]
            nd = nombres_dep()
            filas = consulta("SELECT e.codigo, p.codigo paciente, e.departamento, e.tipo, e.fecha_inicio, e.cama_id FROM HDI_CLI_EPISODIOS e JOIN HDI_CLI_PACIENTES p ON p.id=e.paciente_id"
                             + (" WHERE e.tipo=?" if t else "") + " ORDER BY e.id DESC LIMIT 30", (t,) if t else ())
            for f in filas:
                f["departamento"] = nd.get(f["departamento"], f["departamento"])
            return self._enviar(200, json.dumps(filas, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")
        if ruta == "/api/demo/documentos":
            e, t = q.get("estado", [""])[0], q.get("tipo", [""])[0]
            sql, a = "SELECT d.id, d.codigo, ep.codigo episodio, d.tipo, d.version, d.fecha, d.estado FROM HDI_DOC_DOCUMENTOS d JOIN HDI_CLI_EPISODIOS ep ON ep.id=d.episodio_id WHERE 1=1", []
            if e:
                sql += " AND d.estado=?"; a.append(e)
            if t:
                sql += " AND d.tipo=?"; a.append(t)
            return self._enviar(200, json.dumps(consulta(sql + " ORDER BY d.fecha DESC LIMIT 40", a), ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")
        if ruta == "/favicon.ico":
            ruta = "/assets/marca/favicon.ico"
        if ruta.startswith("/assets/"):
            r = servir_asset(ruta)
            if r is None:
                return self._enviar(404, b"no encontrado", "text/plain; charset=utf-8")
            return self._enviar(200, r[0], r[1])
        if ruta.startswith("/api/"):
            datos = api(ruta)
            if datos is None:
                return self._enviar(404, json.dumps({"error": "no encontrado"}).encode(), "application/json; charset=utf-8")
            return self._enviar(200, json.dumps(datos, ensure_ascii=False, indent=2).encode("utf-8"),
                                "application/json; charset=utf-8")
        if ruta == "/":
            f = WEB / "index.html"
            return self._enviar(200, f.read_bytes(), "text/html; charset=utf-8") if f.exists() else self._enviar(200, vista_inicio(), "text/html; charset=utf-8")
        elif ruta == "/plataforma":
            cuerpo = vista_plataforma(q)
        elif ruta == "/plataforma/admision":
            cuerpo = vista_admision(q)
        elif ruta == "/plataforma/documentos":
            cuerpo = vista_documentos(q)
        elif ruta == "/plataforma/academy":
            cuerpo = vista_academy(q)
        elif ruta == "/plataforma/wiki":
            cuerpo = vista_wiki(q)
        elif ruta in ("/docs", "/docs/"):
            cuerpo = vista_docs_indice()
        elif ruta.startswith("/docs/"):
            cuerpo = vista_doc(ruta[len("/docs/"):])
        elif ruta == "/biblioteca":
            cuerpo = vista_biblioteca(q)
        elif ruta == "/catalogo":
            cuerpo = vista_catalogo()
        else:
            cuerpo = None
        if cuerpo is None:
            return self._enviar(404, pagina("No encontrado", "<h1>404</h1><p>Pagina no encontrada.</p>"),
                                "text/html; charset=utf-8")
        self._enviar(200, cuerpo, "text/html; charset=utf-8")

    def do_POST(self):
        ruta = urlparse(self.path).path
        try:
            n = int(self.headers.get("Content-Length", 0))
            datos = json.loads(self.rfile.read(min(n, 10000)) or b"{}")
        except Exception:
            return self._enviar(400, b'{"error":"json invalido"}', "application/json; charset=utf-8")
        con = db()
        if con is None:
            return self._enviar(503, b'{"error":"sin base demo"}', "application/json; charset=utf-8")
        if ruta == "/api/demo/codificacion":
            if datos.get("estado") not in ("Validado", "Rechazado", "Pendiente") or not isinstance(datos.get("id"), int):
                resp, cod = {"error": "datos no validos"}, 400
            else:
                con.execute("UPDATE HDI_CLI_DIAGNOSTICOS SET estado=? WHERE id=?", (datos["estado"], datos["id"])); con.commit()
                resp, cod = {"ok": True}, 200
        elif ruta == "/api/academy/responder":
            perfil = datos.get("perfil") if datos.get("perfil") in ("Alumno", "Docente", "Administrador") else "Alumno"
            r = academia.corregir(perfil, str(datos.get("ejercicio", "")), datos.get("respuesta", ""))
            resp, cod = (r, 200) if r else ({"error": "ejercicio no valido"}, 400)
        elif ruta == "/api/demo/documento":
            if datos.get("estado") not in ("Validado", "Obsoleto", "En revisión") or not isinstance(datos.get("id"), int):
                resp, cod = {"error": "datos no validos"}, 400
            else:
                con.execute("UPDATE HDI_DOC_DOCUMENTOS SET estado=? WHERE id=?", (datos["estado"], datos["id"])); con.commit()
                resp, cod = {"ok": True}, 200
        elif ruta == "/api/demo/episodio":
            pac = con.execute("SELECT id, centro_id FROM HDI_CLI_PACIENTES WHERE codigo=?", (str(datos.get("paciente", "")),)).fetchone()
            dep, tipo = str(datos.get("departamento", "")), datos.get("tipo")
            if pac is None:
                resp, cod = {"error": "Paciente no encontrado. Use PAC-DEMO-00001 a PAC-DEMO-00500"}, 400
            elif dep not in nombres_dep() or tipo not in ("consulta", "ingreso", "urgencias"):
                resp, cod = {"error": "datos no validos"}, 400
            else:
                nid = con.execute("SELECT COALESCE(MAX(id),0)+1 FROM HDI_CLI_EPISODIOS").fetchone()[0]
                pro = con.execute("SELECT id FROM HDI_ORG_PROFESIONALES WHERE centro_id=? LIMIT 1", (pac["centro_id"],)).fetchone()
                pro = pro[0] if pro else 1
                hoy = datetime.now().date().isoformat()
                codigo = "EP-DEMO-%04d" % nid
                con.execute("INSERT INTO HDI_CLI_EPISODIOS (id,codigo,paciente_id,centro_id,profesional_id,departamento,tipo,fecha_inicio,fecha_fin,cama_id,ficticio) VALUES (?,?,?,?,?,?,?,?,?,?,1)",
                            (nid, codigo, pac["id"], pac["centro_id"], pro, dep, tipo, hoy, hoy if tipo != "ingreso" else None, None))
                con.commit()
                resp, cod = {"codigo": codigo}, 200
        elif ruta == "/api/contratar":
            plan = datos.get("plan")
            if plan == "Centro":
                resp, cod = {"error": "plan no disponible"}, 409
            elif plan not in ("Educativo", "Institución"):
                resp, cod = {"error": "plan no valido"}, 400
            else:
                ref = "SIM-" + uuid.uuid4().hex[:8].upper()
                con.execute("INSERT INTO HDI_DEM_CONTRATACIONES (referencia, plan, nombre, organizacion, creado) VALUES (?,?,?,?,?)",
                            (ref, plan, str(datos.get("nombre", ""))[:60], str(datos.get("organizacion", ""))[:80], datetime.now().isoformat(timespec="seconds")))
                con.commit()
                resp, cod = {"referencia": ref, "simulado": True}, 200
        else:
            resp, cod = {"error": "no encontrado"}, 404
        con.close()
        self._enviar(cod, json.dumps(resp, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")

    def log_message(self, fmt, *args):
        sys.stdout.write("[%s] %s\n" % (datetime.now().strftime("%H:%M:%S"), fmt % args))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8080)
    a = ap.parse_args()
    srv = ThreadingHTTPServer((a.host, a.port), Manejador)
    print("=" * 60)
    print(" HealthData Intelligence - SERVIDOR SIMULADO")
    print(" http://%s:%d/" % (a.host, a.port))
    print(" Documentacion: %s" % DOCS)
    print(" Ctrl+C para detener")
    print("=" * 60)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.")


if __name__ == "__main__":
    main()
