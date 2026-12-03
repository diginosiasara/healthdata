#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera el catalogo maestro de organizacion asistencial (CSV) y comprueba su integridad.

Fuente: documento "Organizacion de departamentos asistenciales segun CIE-10-ES 2026",
con las correcciones C-01 a C-04 de la auditoria (marcadas con origen=auditoria_*).
Los titulos y rangos de capitulo proceden del Tomo I CIE-10-ES 6.a edicion (enero 2026).

Uso: python backend/generators/catalogo_organizacion.py
"""
import csv
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SALIDA = RAIZ / "database" / "demo_data"
SALIDA.mkdir(parents=True, exist_ok=True)
DOC = "documento_departamentos"

AP = [
 ("AP.01", "Medicina de Familia", ["Medicina general y familiar", "Atención a enfermedades crónicas", "Diagnóstico y seguimiento", "Prevención y promoción de la salud", "Atención domiciliaria", "Derivación a Atención Especializada"]),
 ("AP.02", "Pediatría de Atención Primaria", ["Pediatría general", "Seguimiento del desarrollo infantil", "Vacunación y prevención", "Patología infantil", "Atención al adolescente"]),
 ("AP.03", "Enfermería Familiar y Comunitaria", ["Enfermería general", "Control de constantes y seguimiento", "Diabetes y educación diabetológica", "Curas y heridas", "Vacunación", "Cuidados domiciliarios", "Prevención y educación sanitaria"]),
 ("AP.04", "Matrona y Salud Sexual y Reproductiva", ["Seguimiento del embarazo de bajo riesgo", "Preparación al parto", "Puerperio", "Planificación familiar", "Salud sexual y reproductiva"]),
 ("AP.05", "Odontología y Salud Bucodental", ["Odontología general", "Prevención bucodental", "Patología oral", "Higiene bucodental"]),
 ("AP.06", "Fisioterapia de Atención Primaria", ["Rehabilitación funcional básica", "Dolor musculoesquelético", "Prevención de limitaciones funcionales"]),
 ("AP.07", "Trabajo Social Sanitario", ["Valoración social", "Dependencia y vulnerabilidad", "Coordinación sociosanitaria", "Apoyo a cuidadores"]),
 ("AP.08", "Atención Urgente Extrahospitalaria", ["Atención continuada", "Urgencias de Atención Primaria", "Atención domiciliaria urgente", "Coordinación con emergencias"]),
 ("AP.09", "Administración y Admisión", ["Citación", "Recepción de pacientes", "Gestión de agendas", "Tramitación administrativa", "Gestión documental"]),
]
MED = [
 ("Medicina Interna", ["Medicina interna general", "Enfermedades multisistémicas", "Enfermedades complejas", "Diagnóstico diferencial", "Coordinación de pacientes pluripatológicos"]),
 ("Cardiología", ["Cardiología clínica", "Arritmias y electrofisiología", "Cardiopatía isquémica", "Insuficiencia cardíaca", "Hipertensión y riesgo cardiovascular", "Hemodinámica", "Cardiología intervencionista"]),
 ("Neumología", ["Enfermedades respiratorias", "Asma", "EPOC", "Trastornos respiratorios del sueño", "Enfermedades intersticiales", "Broncoscopia"]),
 ("Aparato Digestivo", ["Gastroenterología", "Hepatología", "Enfermedades intestinales", "Enfermedad inflamatoria intestinal", "Patología pancreática y biliar", "Endoscopia digestiva"]),
 ("Endocrinología y Nutrición", ["Diabetes", "Tiroides", "Enfermedades endocrinas", "Obesidad", "Trastornos metabólicos", "Nutrición clínica"]),
 ("Nefrología", ["Enfermedad renal", "Insuficiencia renal", "Glomerulopatías", "Diálisis", "Trasplante renal y seguimiento"]),
 ("Reumatología", ["Artritis", "Enfermedades autoinmunes", "Lupus", "Vasculitis", "Osteoporosis y patología metabólica ósea", "Enfermedades del tejido conectivo"]),
 ("Hematología", ["Anemias", "Trastornos de coagulación", "Leucemias", "Linfomas", "Mieloma", "Hematología clínica y terapéutica"]),
 ("Oncología Médica", ["Oncología general", "Tumores sólidos", "Tratamientos sistémicos", "Seguimiento oncológico", "Cuidados de soporte"]),
 ("Neurología", ["Enfermedades cerebrovasculares", "Epilepsia", "Parkinson y trastornos del movimiento", "Demencias", "Esclerosis múltiple", "Cefaleas", "Enfermedades neuromusculares"]),
 ("Psiquiatría y Salud Mental", ["Psiquiatría general", "Trastornos del estado de ánimo", "Trastornos de ansiedad", "Psicosis", "Trastornos de personalidad", "Psiquiatría infantojuvenil", "Psicología clínica"]),
 ("Dermatología", ["Dermatología clínica", "Dermatosis", "Enfermedades inflamatorias", "Infecciones cutáneas", "Cáncer de piel", "Dermatología quirúrgica"]),
 ("Alergología e Inmunología", ["Alergias respiratorias", "Alergias alimentarias", "Alergias medicamentosas", "Inmunodeficiencias", "Enfermedades alérgicas"]),
 ("Geriatría", ["Valoración geriátrica integral", "Fragilidad", "Deterioro cognitivo", "Pluripatología", "Síndromes geriátricos", "Coordinación sociosanitaria"]),
 ("Enfermedades Infecciosas", ["Infecciones bacterianas", "Infecciones víricas", "Infecciones fúngicas", "Enfermedades parasitarias", "Infecciones complejas", "Infecciones asociadas a la asistencia sanitaria"]),
 ("Cuidados Paliativos", ["Atención paliativa", "Control de síntomas", "Dolor", "Atención al final de la vida", "Apoyo a familiares y cuidadores"]),
]
QUI = [
 ("Cirugía General y Digestiva", ["Cirugía abdominal", "Cirugía colorrectal", "Cirugía hepatobiliopancreática", "Cirugía esofagogástrica", "Cirugía endocrina"], DOC),
 ("Traumatología y Cirugía Ortopédica", ["Columna", "Cadera", "Rodilla", "Hombro", "Mano", "Pie y tobillo", "Traumatología deportiva"], DOC),
 ("Neurocirugía", ["Cirugía craneal", "Cirugía de columna", "Neurocirugía vascular", "Neurocirugía tumoral"], DOC),
 ("Cirugía Cardiovascular", ["Cirugía cardíaca", "Cirugía de grandes vasos"], "auditoria_C-01"),
 ("Angiología y Cirugía Vascular", ["Cirugía vascular"], "auditoria_C-01"),
 ("Cirugía Torácica", ["Pulmón", "Pleura", "Mediastino", "Pared torácica"], DOC),
 ("Urología", ["Riñón", "Vejiga", "Próstata", "Aparato genital masculino", "Urología oncológica"], DOC),
 ("Ginecología", ["Patología ginecológica", "Ginecología oncológica", "Suelo pélvico", "Reproducción"], DOC),
 ("Obstetricia", ["Embarazo", "Parto", "Puerperio", "Medicina maternofetal"], DOC),
 ("Oftalmología", ["Retina", "Glaucoma", "Córnea", "Cataratas", "Oftalmología pediátrica"], DOC),
 ("Otorrinolaringología", ["Oído", "Nariz y senos paranasales", "Laringe y voz", "Audición"], DOC),
 ("Cirugía Maxilofacial", ["Cara", "Mandíbula", "Cavidad oral", "Cirugía craneofacial"], DOC),
 ("Cirugía Plástica y Reparadora", ["Reconstrucción", "Quemados", "Cirugía de la mano", "Cirugía reparadora"], DOC),
 ("Cirugía Pediátrica", ["Cirugía neonatal", "Cirugía abdominal pediátrica", "Urología pediátrica"], DOC),
 ("Anestesiología y Reanimación", ["Anestesia", "Reanimación", "Recuperación", "Dolor"], DOC),
]
DIA = [
 ("Radiodiagnóstico", ["Radiología convencional", "TAC", "Resonancia magnética", "Ecografía", "Mamografía"]),
 ("Medicina Nuclear", ["Gammagrafía", "PET", "Otras técnicas de medicina nuclear"]),
 ("Análisis Clínicos", ["Bioquímica", "Hematimetría", "Análisis de laboratorio"]),
 ("Microbiología", ["Bacteriología", "Virología", "Micología", "Parasitología"]),
 ("Anatomía Patológica", ["Biopsias", "Citologías", "Histopatología", "Patología molecular"]),
 ("Genética Clínica", ["Diagnóstico genético", "Asesoramiento genético"]),
 ("Neurofisiología Clínica", ["EEG", "EMG", "Potenciales evocados", "Estudios del sueño"]),
]
# Nutrición Clínica pasa a unidad de Endocrinología y Nutrición (hallazgo C-02)
TER = ["Rehabilitación y Medicina Física", "Fisioterapia especializada", "Terapia ocupacional", "Logopedia",
       "Oncología Radioterápica", "Medicina del Dolor", "Medicina Intensiva", "Urgencias Hospitalarias",
       "Medicina Preventiva", "Medicina del Trabajo", "Farmacia Hospitalaria"]

filas = []


def add(cod, padre, tipo, nivel, cat, nombre, origen=DOC, nota=""):
    # Confirmado por el promotor el 2026-12-01 (decision D-06 y filas de la auditoria). No hay revision clinica externa.
    confirmado = origen.startswith("auditoria") or nombre == "Nutrición clínica"
    estado = "confirmado" if confirmado else "propuesto"
    if confirmado and not nota:
        nota = "Confirmado por el promotor 2026-12-01"
    filas.append([cod, padre, tipo, nivel, cat, nombre, origen, estado, nota])


def bloque(pref, cat, lista):
    for i, item in enumerate(lista, 1):
        nombre, unidades = item[0], item[1]
        origen = item[2] if len(item) > 2 else DOC
        c = "AE.%s.%02d" % (pref, i)
        add(c, "AE", "departamento", "AE", cat, nombre, origen)
        for j, u in enumerate(unidades, 1):
            add("%s.%02d" % (c, j), c, "unidad", "AE", cat, u, origen)


add("AP", "", "nivel_asistencial", "AP", "primaria", "Atención Primaria")
add("AE", "", "nivel_asistencial", "AE", "especializada", "Atención Especializada")
for c, n, us in AP:
    add(c, "AP", "departamento", "AP", "primaria", n)
    for i, u in enumerate(us, 1):
        add("%s.%02d" % (c, i), c, "unidad", "AP", "primaria", u)

bloque("M", "medica", MED)
n = len(MED) + 1
cped = "AE.M.%02d" % n
add(cped, "AE", "departamento", "AE", "medica", "Pediatría y Neonatología (hospitalaria)", "auditoria_C-01",
    "Cubre Pediatría y Neonatología, citadas en la tabla CIE sin departamento definido")
for j, u in enumerate(["Pediatría hospitalaria", "Neonatología"], 1):
    add("%s.%02d" % (cped, j), cped, "unidad", "AE", "medica", u, "auditoria_C-01")
bloque("Q", "quirurgica", QUI)
bloque("D", "diagnostica", DIA)
for i, nombre in enumerate(TER, 1):
    add("AE.T.%02d" % i, "AE", "departamento", "AE", "terapeutica_soporte", nombre)
curg = "AE.T.%02d" % (TER.index("Urgencias Hospitalarias") + 1)
add(curg + ".01", curg, "unidad", "AE", "terapeutica_soporte", "Toxicología clínica", "auditoria_C-01",
    "Toxicología citada en la tabla CIE (cap. 19) sin departamento definido")

# Titulos y rangos: Tomo I CIE-10-ES 6.a edicion, enero 2026. Relacion departamento-capitulo: orientativa.
CAP = [
 (1, "Ciertas Enfermedades Infecciosas y Parasitarias", "A00-B99", ["Enfermedades Infecciosas", "Medicina Interna", "Pediatría y Neonatología (hospitalaria)"]),
 (2, "Neoplasias", "C00-D49", ["Oncología Médica", "Hematología", "Cirugía General y Digestiva", "Anatomía Patológica", "Oncología Radioterápica"]),
 (3, "Enfermedades de la Sangre y Órganos Hematopoyéticos y Ciertos Trastornos que Afectan al Mecanismo Inmunológico", "D50-D89", ["Hematología", "Alergología e Inmunología", "Medicina Interna"]),
 (4, "Enfermedades Endocrinas, Nutricionales y Metabólicas", "E00-E89", ["Endocrinología y Nutrición", "Medicina Interna"]),
 (5, "Trastornos Mentales, del Comportamiento y del Desarrollo Neurológico", "F01-F99", ["Psiquiatría y Salud Mental"]),
 (6, "Enfermedades del Sistema Nervioso", "G00-G99", ["Neurología", "Neurocirugía", "Neurofisiología Clínica"]),
 (7, "Enfermedades del Ojo y sus Anexos", "H00-H59", ["Oftalmología"]),
 (8, "Enfermedades del Oído y de la Apófisis Mastoides", "H60-H95", ["Otorrinolaringología"]),
 (9, "Enfermedades del Aparato Circulatorio", "I00-I99", ["Cardiología", "Cirugía Cardiovascular", "Angiología y Cirugía Vascular"]),
 (10, "Enfermedades del Aparato Respiratorio", "J00-J99", ["Neumología", "Cirugía Torácica", "Pediatría y Neonatología (hospitalaria)"]),
 (11, "Enfermedades del Aparato Digestivo", "K00-K95", ["Aparato Digestivo", "Cirugía General y Digestiva"]),
 (12, "Enfermedades de la Piel y del Tejido Subcutáneo", "L00-L99", ["Dermatología", "Cirugía Plástica y Reparadora"]),
 (13, "Enfermedades del Aparato Musculoesquelético y del Tejido Conectivo", "M00-M99", ["Reumatología", "Traumatología y Cirugía Ortopédica", "Rehabilitación y Medicina Física"]),
 (14, "Enfermedades del Aparato Genitourinario", "N00-N99", ["Nefrología", "Urología", "Ginecología"]),
 (15, "Embarazo, Parto y Puerperio", "O00-O9A", ["Obstetricia", "Ginecología"]),
 (16, "Ciertas Afecciones Originadas en el Período Perinatal", "P00-P96", ["Pediatría y Neonatología (hospitalaria)"]),
 (17, "Malformaciones Congénitas, Deformidades y Anomalías Cromosómicas", "Q00-Q99", ["Genética Clínica", "Pediatría y Neonatología (hospitalaria)", "Cirugía Pediátrica"]),
 (18, "Síntomas, Signos y Resultados Anormales de Pruebas Complementarias, no Clasificados Bajo Otro Concepto", "R00-R99", []),
 (19, "Lesiones Traumáticas, Envenenamientos y Otras Consecuencias de Causas Externas", "S00-T88", ["Urgencias Hospitalarias", "Traumatología y Cirugía Ortopédica"]),
 (20, "Causas Externas de Morbilidad", "V00-Y99", ["Urgencias Hospitalarias", "Traumatología y Cirugía Ortopédica", "Medicina Preventiva"]),
 (21, "Factores que influyen en el Estado de Salud y Contacto con los Servicios Sanitarios", "Z00-Z99", ["Medicina Preventiva"]),
 (22, "Códigos para Propósitos Especiales", "U00-U85", []),
]
TRANSVERSAL = {
    18: "Todas las especialidades según el caso",
    19: "Toxicología clínica (unidad de Urgencias Hospitalarias) y otras especialidades",
    21: "Atención Primaria y todas las especialidades",
    22: "Servicios que deban registrar los supuestos del capítulo",
}
dep = {f[5]: f[0] for f in filas if f[2] == "departamento"}


def escribir(nombre, cab, datos):
    with open(SALIDA / nombre, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(cab)
        w.writerows(datos)


rel = []
for c, _, _, deps in CAP:
    for d in deps:
        rel.append([dep[d], c, "orientativa", DOC])  # KeyError si un nombre no existe en el catalogo

escribir("org_catalogo_maestro.csv",
         ["codigo", "codigo_padre", "tipo", "nivel_asistencial", "categoria", "nombre", "origen", "estado", "notas"], filas)
escribir("cie10_capitulos.csv",
         ["capitulo", "titulo_oficial", "rango_codigos", "version_clasificacion", "nota_relacion_transversal"],
         [[c, t, r, "CIE-10-ES Diagnósticos 6.ª ed. enero 2026", TRANSVERSAL.get(c, "")] for c, t, r, _ in CAP])
escribir("org_departamento_capitulo.csv", ["codigo_departamento", "capitulo", "tipo_relacion", "origen"], rel)

errores = []
codigos = [f[0] for f in filas]
if len(codigos) != len(set(codigos)):
    errores.append("codigos duplicados")
cs = set(codigos)
errores += ["padre inexistente: %s" % f[0] for f in filas if f[1] and f[1] not in cs]
nombres = [f[5] for f in filas if f[2] == "departamento"]
if len(nombres) != len(set(nombres)):
    errores.append("nombres de departamento duplicados")
if len(CAP) != 22:
    errores.append("los capitulos no son 22")
if errores:
    print("ERRORES:", *errores, sep="\n  ")
    sys.exit(1)
print("OK: %d filas | %d departamentos | %d unidades | %d capitulos | %d relaciones | %d filas marcadas por auditoria" % (
    len(filas), len(nombres), sum(1 for f in filas if f[2] == "unidad"), len(CAP), len(rel),
    sum(1 for f in filas if f[6].startswith("auditoria"))))
