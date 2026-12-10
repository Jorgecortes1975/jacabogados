#!/usr/bin/env python3
"""Genera un informe Word de ALIADO a partir de una especificación JSON.

Uso: python3 generar_docx.py especificacion.json salida.docx

Formato de la especificación (ver ejemplos/ejemplo-sintetico.json):
{
  "titulo": "...", "subtitulo": "...", "codigo_asunto": "ASU-000",
  "fecha_corte": "AAAA-MM-DD", "estado": "PASS|CONDITIONAL|BLOCKED",
  "reservado": true, "responsable": "...",
  "bloques": [
    {"tipo": "h1", "texto": "..."},
    {"tipo": "p", "texto": "..."},
    {"tipo": "lista", "items": ["..."]},
    {"tipo": "numerada", "items": ["..."]},
    {"tipo": "tabla", "encabezados": ["..."], "filas": [["..."]]},
    {"tipo": "aviso", "texto": "..."},
    {"tipo": "salto"}
  ]
}
No inventa contenido: solo da formato a lo que recibe.
"""
import json
import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

ESTADOS = {"PASS", "CONDITIONAL", "BLOCKED"}
COLOR_PRIMARIO = RGBColor(0x1F, 0x3A, 0x5F)


def sombrear(celda, color_hex):
    props = celda._tc.get_or_add_tcPr()
    sombra = OxmlElement("w:shd")
    sombra.set(qn("w:val"), "clear")
    sombra.set(qn("w:color"), "auto")
    sombra.set(qn("w:fill"), color_hex)
    props.append(sombra)


def encabezado_y_pie(doc, spec):
    seccion = doc.sections[0]
    if spec.get("reservado"):
        p = seccion.header.paragraphs[0]
        p.text = "ALIADO Consultoría y Gobernanza S.A.S. Reservado. No radicar ni entregar."
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for r in p.runs:
            r.font.size = Pt(8)
            r.font.color.rgb = RGBColor(0x80, 0x80, 0x80)
    pie = seccion.footer.paragraphs[0]
    estado = spec.get("estado", "")
    partes = []
    if estado:
        partes.append(f"Estado de validación: {estado}")
    partes.append("Revisión final del abogado responsable pendiente")
    pie.text = " | ".join(partes)
    pie.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in pie.runs:
        r.font.size = Pt(8)


def portada(doc, spec):
    t = doc.add_paragraph()
    r = t.add_run(spec.get("titulo", "Informe"))
    r.bold = True
    r.font.size = Pt(18)
    r.font.color.rgb = COLOR_PRIMARIO
    if spec.get("subtitulo"):
        s = doc.add_paragraph()
        rs = s.add_run(spec["subtitulo"])
        rs.font.size = Pt(12)
        rs.italic = True
    metas = []
    if spec.get("codigo_asunto"):
        metas.append(("Asunto", spec["codigo_asunto"]))
    if spec.get("fecha_corte"):
        metas.append(("Fecha de corte", spec["fecha_corte"]))
    if spec.get("estado"):
        metas.append(("Estado", spec["estado"]))
    if spec.get("responsable"):
        metas.append(("Responsable de revisión", spec["responsable"]))
    if metas:
        tabla = doc.add_table(rows=0, cols=2)
        tabla.style = "Table Grid"
        tabla.alignment = WD_TABLE_ALIGNMENT.LEFT
        for clave, valor in metas:
            fila = tabla.add_row().cells
            fila[0].text = clave
            fila[1].text = str(valor)
            sombrear(fila[0], "E8EEF5")
            for c in fila:
                for p in c.paragraphs:
                    for r in p.runs:
                        r.font.size = Pt(10)
    doc.add_paragraph()


def bloque(doc, b):
    tipo = b.get("tipo", "p")
    if tipo == "h1":
        doc.add_heading(b["texto"], level=1)
    elif tipo == "h2":
        doc.add_heading(b["texto"], level=2)
    elif tipo == "p":
        doc.add_paragraph(b["texto"])
    elif tipo == "lista":
        for item in b["items"]:
            doc.add_paragraph(item, style="List Bullet")
    elif tipo == "numerada":
        for item in b["items"]:
            doc.add_paragraph(item, style="List Number")
    elif tipo == "tabla":
        enc = b["encabezados"]
        tabla = doc.add_table(rows=1, cols=len(enc))
        tabla.style = "Table Grid"
        for i, texto in enumerate(enc):
            celda = tabla.rows[0].cells[i]
            celda.text = texto
            sombrear(celda, "1F3A5F")
            for p in celda.paragraphs:
                for r in p.runs:
                    r.bold = True
                    r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                    r.font.size = Pt(9)
        for fila in b["filas"]:
            celdas = tabla.add_row().cells
            for i, texto in enumerate(fila):
                celdas[i].text = str(texto)
                for p in celdas[i].paragraphs:
                    for r in p.runs:
                        r.font.size = Pt(9)
        doc.add_paragraph()
    elif tipo == "aviso":
        tabla = doc.add_table(rows=1, cols=1)
        tabla.style = "Table Grid"
        celda = tabla.rows[0].cells[0]
        celda.text = b["texto"]
        sombrear(celda, "FFF4D6")
        doc.add_paragraph()
    elif tipo == "salto":
        doc.add_page_break()
    else:
        raise ValueError(f"Tipo de bloque no soportado: {tipo}")


def generar(spec, salida):
    if spec.get("estado") and spec["estado"] not in ESTADOS:
        raise ValueError("estado debe ser PASS, CONDITIONAL o BLOCKED")
    doc = Document()
    estilo = doc.styles["Normal"]
    estilo.font.name = "Calibri"
    estilo.font.size = Pt(10.5)
    encabezado_y_pie(doc, spec)
    portada(doc, spec)
    for b in spec.get("bloques", []):
        bloque(doc, b)
    doc.save(salida)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Uso: generar_docx.py especificacion.json salida.docx")
    with open(sys.argv[1], encoding="utf-8") as f:
        generar(json.load(f), sys.argv[2])
    print(f"Generado: {sys.argv[2]}")
