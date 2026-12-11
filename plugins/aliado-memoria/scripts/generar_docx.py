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
Antes de escribir, la especificación se valida: fecha_corte en AAAA-MM-DD,
tipos de bloque conocidos y filas de tabla con tantas celdas como encabezados.

Si la especificación incluye "controles" (lista de {"id", "descripcion",
"severidad": critica|mayor|menor, "resultado": cumple|no_cumple|no_verificado}),
el estado se calcula con ellos. Un estado declarado distinto produce error.
Sin controles, el estado declarado solo puede ser CONDITIONAL o BLOCKED:
un PASS siempre debe estar respaldado por controles.

No inventa contenido: solo da formato a lo que recibe.
"""
import datetime
import json
import re
import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

ESTADOS = {"PASS", "CONDITIONAL", "BLOCKED"}
SEVERIDADES = {"critica", "mayor", "menor"}
RESULTADOS = {"cumple", "no_cumple", "no_verificado"}
COLOR_PRIMARIO = RGBColor(0x1F, 0x3A, 0x5F)
IDENTIDAD = "ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S."
TIPOS_BLOQUE = {"h1", "h2", "p", "lista", "numerada", "tabla", "aviso", "salto"}
FORMATO_FECHA = re.compile(r"\d{4}-\d{2}-\d{2}")


def estado_desde_controles(controles):
    """Calcula el estado a partir de los controles de validación.

    Regla (aliado-validacion): cualquier control crítico que no cumpla o no
    esté verificado deja el informe en BLOCKED. Un control mayor que no cumpla
    deja CONDITIONAL. Los controles menores no cambian el estado.
    """
    if not isinstance(controles, list):
        raise ValueError("controles debe ser una lista")
    if not controles:
        raise ValueError("controles vacío: sin controles no hay base para calcular el estado")
    for n, c in enumerate(controles, start=1):
        if not isinstance(c, dict):
            raise ValueError(f"control {n}: debe ser un objeto con id, descripcion, severidad y resultado")
        if c.get("severidad") not in SEVERIDADES:
            raise ValueError(f"severidad inválida en el control {c.get('id')}: {c.get('severidad')}")
        if c.get("resultado") not in RESULTADOS:
            raise ValueError(f"resultado inválido en el control {c.get('id')}: {c.get('resultado')}")
    if any(c["resultado"] != "cumple" for c in controles if c["severidad"] == "critica"):
        return "BLOCKED"
    if any(c["resultado"] != "cumple" for c in controles if c["severidad"] == "mayor"):
        return "CONDITIONAL"
    return "PASS"


def validar_especificacion(spec):
    """Revisa la especificación completa antes de crear el documento.

    Así un error de formato nunca deja un .docx a medio escribir.
    """
    if not isinstance(spec, dict):
        raise ValueError("la especificación debe ser un objeto JSON")
    fecha = spec.get("fecha_corte")
    if fecha:
        try:
            if not FORMATO_FECHA.fullmatch(fecha):
                raise ValueError
            datetime.date.fromisoformat(fecha)
        except (TypeError, ValueError):
            raise ValueError(f"fecha_corte debe tener el formato AAAA-MM-DD: {fecha}") from None
    bloques = spec.get("bloques", [])
    if not isinstance(bloques, list):
        raise ValueError("bloques debe ser una lista")
    for n, b in enumerate(bloques, start=1):
        if not isinstance(b, dict):
            raise ValueError(f"bloque {n}: debe ser un objeto con el campo tipo")
        tipo = b.get("tipo", "p")
        if tipo not in TIPOS_BLOQUE:
            raise ValueError(f"bloque {n}: tipo no soportado: {tipo}")
        if tipo in {"h1", "h2", "p", "aviso"} and not isinstance(b.get("texto"), str):
            raise ValueError(f"bloque {n} ({tipo}): falta el campo texto")
        if tipo in {"lista", "numerada"}:
            items = b.get("items")
            if not isinstance(items, list):
                raise ValueError(f"bloque {n} ({tipo}): falta la lista items")
            if not all(isinstance(i, str) for i in items):
                raise ValueError(f"bloque {n} ({tipo}): cada ítem debe ser texto")
        if tipo == "tabla":
            enc = b.get("encabezados")
            if not isinstance(enc, list) or not enc:
                raise ValueError(f"bloque {n} (tabla): encabezados vacío o ausente")
            if not all(isinstance(e, str) for e in enc):
                raise ValueError(f"bloque {n} (tabla): cada encabezado debe ser texto")
            filas = b.get("filas", [])
            if not isinstance(filas, list):
                raise ValueError(f"bloque {n} (tabla): filas debe ser una lista")
            for i, fila in enumerate(filas, start=1):
                if not isinstance(fila, list) or len(fila) != len(enc):
                    raise ValueError(
                        f"bloque {n} (tabla): la fila {i} tiene {len(fila) if isinstance(fila, list) else 0} "
                        f"celdas y los encabezados son {len(enc)}"
                    )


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
        p.text = f"{IDENTIDAD} Reservado. No radicar ni entregar."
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
        for fila in b.get("filas", []):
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


def tabla_controles(doc, controles):
    doc.add_heading("Controles que determinan el estado", level=1)
    tabla = doc.add_table(rows=1, cols=4)
    tabla.style = "Table Grid"
    for i, texto in enumerate(["Control", "Descripción", "Severidad", "Resultado"]):
        celda = tabla.rows[0].cells[i]
        celda.text = texto
        sombrear(celda, "1F3A5F")
        for p in celda.paragraphs:
            for r in p.runs:
                r.bold = True
                r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                r.font.size = Pt(9)
    for c in controles:
        celdas = tabla.add_row().cells
        valores = [c.get("id", ""), c.get("descripcion", ""), c["severidad"], c["resultado"]]
        for i, texto in enumerate(valores):
            celdas[i].text = str(texto)
            for p in celdas[i].paragraphs:
                for r in p.runs:
                    r.font.size = Pt(9)
    doc.add_paragraph()


def generar(spec, salida):
    if spec.get("estado") and spec["estado"] not in ESTADOS:
        raise ValueError("estado debe ser PASS, CONDITIONAL o BLOCKED")
    controles = spec.get("controles")
    if controles is None and spec.get("estado") == "PASS":
        raise ValueError(
            "un estado PASS exige controles que lo respalden; sin controles declare CONDITIONAL o BLOCKED"
        )
    if controles is not None:
        calculado = estado_desde_controles(controles)
        if spec.get("estado") and spec["estado"] != calculado:
            raise ValueError(
                f"estado declarado {spec['estado']} no coincide con el calculado {calculado} "
                "a partir de los controles"
            )
        spec["estado"] = calculado
    validar_especificacion(spec)
    doc = Document()
    estilo = doc.styles["Normal"]
    estilo.font.name = "Calibri"
    estilo.font.size = Pt(10.5)
    encabezado_y_pie(doc, spec)
    portada(doc, spec)
    for b in spec.get("bloques", []):
        bloque(doc, b)
    if controles is not None:
        tabla_controles(doc, controles)
    doc.save(salida)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Uso: generar_docx.py especificacion.json salida.docx")
    with open(sys.argv[1], encoding="utf-8") as f:
        generar(json.load(f), sys.argv[2])
    print(f"Generado: {sys.argv[2]}")
