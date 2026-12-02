#!/usr/bin/env python3
"""Construye ALIADO_LAB03_HorasExtrasRecargos_v1.0.xlsx (sin macros).

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

Fundamento verificado en texto oficial (casos/validacion_plantillas_laborales_L1_L5.md):
  - CST art. 168: recargo nocturno 35 %, extra diurna 25 %, extra nocturna 75 %.
  - Ley 2101 de 2021, arts. 2 y 3: jornada máxima por fecha (47, 46, 44, 42 horas).
  - Ley 2466 de 2025, art. 14, parágrafo transitorio: recargo dominical y festivo gradual
    (75 % antes del 1/07/2025; 80 %; 90 %; 100 % desde el 1/07/2027 o si el empleador lo aplica).
PENDIENTE: acumulación del recargo dominical con la hora extra (jurisprudencia) y convención
de horas mensuales (jornada × 30 / 7). Se calcula con la convención y se advierte.

Hojas: 0 PORTADA, 1 MANUAL DE USO, 2 DATOS DE ENTRADA, 3 PARÁMETROS NORMATIVOS, 4 BASE DE DATOS,
5 MOTOR DE CÁLCULO, 6 RESULTADOS, 7 INFORME, 8 FUENTES OFICIALES, 9 CONTROL DE CALIDAD, 10 HISTORIAL.
"""
import datetime as dt
import os
import sys

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

INSTITUCION = "ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S."
FECHA = dt.date(2026, 12, 2)
FILL_IN = PatternFill("solid", fgColor="FFF2CC")
FILL_AUTO = PatternFill("solid", fgColor="E7E6E6")
FILL_PEND = PatternFill("solid", fgColor="F8CBAD")
FILL_HDR = PatternFill("solid", fgColor="1F3864")
OK_FILL = PatternFill("solid", fgColor="C6EFCE")
ERR_FILL = PatternFill("solid", fgColor="FFC7CE")

# Conceptos: (nombre, etiqueta, fórmula del factor sobre el valor hora)
# factor = 1 + extra, o recargo, o 1 + recargo dominical + recargo (según corresponda).
CONCEPTOS = [
    ("extra_diurna", "Hora extra diurna", "1+0,25"),
    ("extra_nocturna", "Hora extra nocturna", "1+0,75"),
    ("recargo_nocturno", "Recargo nocturno", "0,35"),
    ("extra_festiva_diurna", "Hora extra dominical o festiva diurna", "1+R+0,25"),
    ("extra_festiva_nocturna", "Hora extra dominical o festiva nocturna", "1+R+0,75"),
    ("recargo_festivo_diurno", "Recargo dominical o festivo diurno", "R"),
    ("recargo_festivo_nocturno", "Recargo dominical o festivo nocturno", "R+0,35"),
]


def hdr(ws, fila, cols):
    for j, c in enumerate(cols, start=1):
        cell = ws.cell(fila, j, c)
        cell.fill = FILL_HDR
        cell.font = Font(bold=True, color="FFFFFF")
        cell.alignment = Alignment(wrap_text=True, vertical="center")


def construir(ruta):
    wb = Workbook()
    wb.remove(wb.active)

    ws = wb.create_sheet("0 PORTADA")
    ws["A1"] = INSTITUCION
    ws["A1"].font = Font(bold=True, size=13, color="1F3864")
    ws["A2"] = "Horas extras y recargos (L3)"
    ws["A2"].font = Font(bold=True, size=12)
    for i, (k, v) in enumerate([
        ("Código institucional", "ALIADO_LAB03_HorasExtrasRecargos"), ("Versión", "1.0"),
        ("Fecha de última actualización", FECHA.isoformat()),
        ("Fecha de última verificación normativa", "2026-12-02 (CST art. 168; Ley 2101/2021; Ley 2466/2025)"),
        ("Estado operativo", "PENDIENTE_VERIFICACION"),
        ("Descripción", "Calcula el valor de horas extras y recargos según la jornada y el recargo dominical y festivo vigentes en la fecha de liquidación."),
    ], start=4):
        ws.cell(i, 1, k).font = Font(bold=True)
        ws.cell(i, 2, v)
    ws.column_dimensions["A"].width = 40
    ws.column_dimensions["B"].width = 100

    ws = wb.create_sheet("1 MANUAL DE USO")
    ws["A1"] = "Manual de uso"
    ws["A1"].font = Font(bold=True, size=12)
    for i, t in enumerate([
        "1. Escriba expediente, cliente, salario mensual, fecha de liquidación y si el empleador aplica el 100 % del recargo.",
        "2. Escriba en las celdas amarillas las horas de cada concepto (horas trabajadas en el periodo).",
        "3. Revise 9 CONTROL DE CALIDAD: todas las filas deben decir OK.",
        "4. Lea 6 RESULTADOS y 7 INFORME. Para el PDF, ejecute GenerarInforme (ALIADO_Informe.bas).",
        "Valor hora = salario mensual / (jornada semanal × 30 / 7). Valor de cada concepto = valor hora × factor × horas.",
        "PENDIENTE: la convención jornada × 30 / 7 es de cálculo, no mandato legal; y la acumulación del recargo dominical con la hora extra sigue sin jurisprudencia verificada.",
        "No sustituye la verificación del abogado responsable.",
    ], start=3):
        ws.cell(i, 1, t).alignment = Alignment(wrap_text=True)
    ws.column_dimensions["A"].width = 130

    ws = wb.create_sheet("2 DATOS DE ENTRADA")
    ws["A1"] = "Datos de entrada (celdas amarillas)"
    ws["A1"].font = Font(bold=True)
    for i, (k, v, fmt) in enumerate([
        ("ID de expediente", "EXP-EJEMPLO-001", None), ("ID de cliente", "CLI-EJEMPLO-001", None),
        ("Salario mensual (pesos)", 2000000, "#,##0"),
        ("Fecha de liquidación", dt.date(2026, 12, 2), "yyyy-mm-dd"),
        ("¿El empleador aplica el 100 % del recargo? (SI/NO)", "NO", None),
    ], start=3):
        ws.cell(i, 1, k)
        c = ws.cell(i, 2, v)
        c.fill = FILL_IN
        if fmt:
            c.number_format = fmt
    dv_si = DataValidation(type="list", formula1='"SI,NO"', allow_blank=False)
    ws.add_data_validation(dv_si)
    dv_si.add("B7")
    ws["A10"] = "Horas por concepto (en el periodo)"
    ws["A10"].font = Font(bold=True)
    hdr(ws, 11, ["Concepto", "Horas"])
    for i, (clave, etiqueta, _) in enumerate(CONCEPTOS, start=12):
        ws.cell(i, 1, etiqueta)
        ejemplo = {"extra_diurna": 2, "extra_festiva_diurna": 1}.get(clave, 0)
        c = ws.cell(i, 2, ejemplo)
        c.fill = FILL_IN
    dv_h = DataValidation(type="decimal", operator="greaterThanOrEqual", formula1="0")
    ws.add_data_validation(dv_h)
    dv_h.add("B12:B18")
    ws.column_dimensions["A"].width = 52
    ws.column_dimensions["B"].width = 26

    ws = wb.create_sheet("3 PARÁMETROS NORMATIVOS")
    hdr(ws, 1, ["Fecha desde", "Jornada máxima semanal (horas)", "Fuente", "Estado"])
    jornadas = [(dt.date(2000, 1, 1), 48), (dt.date(2023, 7, 15), 47), (dt.date(2024, 7, 15), 46),
                (dt.date(2025, 7, 15), 44), (dt.date(2026, 7, 15), 42)]
    for i, (f, h) in enumerate(jornadas, start=2):
        ws.cell(i, 1, f).number_format = "yyyy-mm-dd"
        ws.cell(i, 2, h)
        ws.cell(i, 3, "Ley 2101 de 2021, arts. 2 y 3 (Gestor Normativo)")
        ws.cell(i, 4, "VERIFICADO")
    hdr(ws, 9, ["Fecha desde", "Recargo dominical y festivo (%)", "Fuente", "Estado"])
    recargos = [(dt.date(2000, 1, 1), 0.75), (dt.date(2025, 7, 1), 0.80), (dt.date(2026, 7, 1), 0.90),
                (dt.date(2027, 7, 1), 1.00)]
    for i, (f, r) in enumerate(recargos, start=10):
        ws.cell(i, 1, f).number_format = "yyyy-mm-dd"
        ws.cell(i, 2, r).number_format = "0%"
        ws.cell(i, 3, "Ley 2466 de 2025, art. 14, parágrafo transitorio (Gestor Normativo)")
        ws.cell(i, 4, "VERIFICADO")
    hdr(ws, 15, ["Parámetro", "Valor", "Fuente", "Estado"])
    otros = [
        ("Recargo nocturno", 0.35, "CST art. 168", "VERIFICADO"),
        ("Extra diurna", 0.25, "CST art. 168", "VERIFICADO"),
        ("Extra nocturna", 0.75, "CST art. 168", "VERIFICADO"),
        ("Días del mes para la convención", 30, "Convención de cálculo, no norma", "PENDIENTE"),
        ("Divisor de semanas para la convención", 7, "Convención de cálculo, no norma", "PENDIENTE"),
    ]
    for i, f in enumerate(otros, start=16):
        for j, v in enumerate(f, start=1):
            c = ws.cell(i, j, v)
            if j == 4 and v == "PENDIENTE":
                c.fill = FILL_PEND
    ws.column_dimensions["A"].width = 38
    ws.column_dimensions["B"].width = 30
    ws.column_dimensions["C"].width = 60
    ws.column_dimensions["D"].width = 14

    ws = wb.create_sheet("4 BASE DE DATOS")
    ws["A1"] = "Sin base de datos externa: las tablas de jornada y recargo están en 3 PARÁMETROS NORMATIVOS."
    ws.column_dimensions["A"].width = 100

    ws = wb.create_sheet("5 MOTOR DE CÁLCULO")
    ws["A1"] = "Motor de cálculo — no editar (hoja protegida sin contraseña)"
    ws["A1"].font = Font(bold=True)
    par = "'3 PARÁMETROS NORMATIVOS'!"
    ent = "'2 DATOS DE ENTRADA'!"
    m = [
        ("Jornada semanal vigente (horas)", f"=LOOKUP({ent}B6,{par}$A$2:$A$6,{par}$B$2:$B$6)"),
        ("Horas mensuales (convención)", f"=B3*{par}$B$19/{par}$B$20"),
        ("Recargo dominical y festivo aplicable (%)",
         f"=IF({ent}B7=\"SI\",1,LOOKUP({ent}B6,{par}$A$10:$A$13,{par}$B$10:$B$13))"),
        ("Valor hora (pesos)", f"={ent}B5/B4"),
    ]
    for i, (k, f) in enumerate(m, start=3):
        ws.cell(i, 1, k)
        c = ws.cell(i, 2, f)
        c.fill = FILL_AUTO
    hdr(ws, 8, ["Concepto", "Horas", "Factor", "Valor"])
    for i, (clave, etiqueta, formula) in enumerate(CONCEPTOS, start=9):
        ws.cell(i, 1, etiqueta)
        ws.cell(i, 2, f"={ent}B{12 + (i - 9)}")
        if formula == "1+0,25":
            fx = f"=1+{par}$B$17"
        elif formula == "1+0,75":
            fx = f"=1+{par}$B$18"
        elif formula == "0,35":
            fx = f"={par}$B$16"
        elif formula == "1+R+0,25":
            fx = f"=1+$B$5+{par}$B$17"
        elif formula == "1+R+0,75":
            fx = f"=1+$B$5+{par}$B$18"
        elif formula == "R":
            fx = "=$B$5"
        else:
            fx = f"=$B$5+{par}$B$16"
        ws.cell(i, 3, fx)
        ws.cell(i, 4, f"=ROUND($B$6*C{i}*B{i},2)")
        for j in range(1, 5):
            ws.cell(i, j).fill = FILL_AUTO
    ws.column_dimensions["A"].width = 46
    for col in "BCD":
        ws.column_dimensions[col].width = 20
    ws.protection.sheet = True

    ws = wb.create_sheet("6 RESULTADOS")
    ws["A1"] = "Resultados"
    ws["A1"].font = Font(bold=True)
    ws["A3"] = "Valor hora (pesos)"
    ws["B3"] = "='5 MOTOR DE CÁLCULO'!B6"
    ws["A4"] = "Total de horas extras y recargos (pesos)"
    ws["B4"] = "=SUM('5 MOTOR DE CÁLCULO'!D9:D15)"
    ws["A5"] = "Recargo dominical y festivo aplicado"
    ws["B5"] = "='5 MOTOR DE CÁLCULO'!B5"
    ws["A6"] = "Estado de controles"
    ws["B6"] = "=IF(COUNTIF('9 CONTROL DE CALIDAD'!C3:C8,\"ERROR\")=0,\"OK\",\"REVISAR\")"
    for c_ in ("B3", "B4", "B5", "B6"):
        ws[c_].fill = FILL_AUTO
    ws["B3"].number_format = "#,##0.00"
    ws["B4"].number_format = "#,##0.00"
    ws["B5"].number_format = "0%"
    ws.column_dimensions["A"].width = 44
    ws.column_dimensions["B"].width = 22
    ws.protection.sheet = True

    ws = wb.create_sheet("7 INFORME")
    ws["A1"] = ("=\"Expediente \"&'2 DATOS DE ENTRADA'!B3&\": valor hora $\"&TEXT('6 RESULTADOS'!B3,\"#,##0.00\")"
                "&\". Total horas extras y recargos: $\"&TEXT('6 RESULTADOS'!B4,\"#,##0.00\")"
                "&\". Recargo dominical aplicado: \"&TEXT('6 RESULTADOS'!B5,\"0%\")&\". Controles: \"&'6 RESULTADOS'!B6&\".\"")
    ws["A3"] = "Advertencia: la convención jornada × 30 / 7 y la acumulación del recargo dominical con la hora extra están PENDIENTES."
    ws.column_dimensions["A"].width = 130

    ws = wb.create_sheet("8 FUENTES OFICIALES")
    hdr(ws, 1, ["Norma", "Contenido usado", "Estado de verificación"])
    for i, f in enumerate([
        ("CST art. 168", "Recargos nocturno 35 %, extra diurna 25 %, extra nocturna 75 %", "Verificado en texto (leyes.co, 01/12/2026)"),
        ("Ley 2101 de 2021, arts. 2 y 3", "Jornada máxima por fecha", "Verificado en texto (Gestor Normativo)"),
        ("Ley 2466 de 2025, art. 14, parágrafo transitorio", "Recargo dominical y festivo gradual", "Verificado en texto (Gestor Normativo)"),
        ("Jurisprudencia de la Sala Laboral sobre acumulación del recargo dominical con la hora extra", "Regla de acumulación", "PENDIENTE"),
    ], start=2):
        for j, v in enumerate(f, start=1):
            ws.cell(i, j, v).alignment = Alignment(wrap_text=True, vertical="top")
    for col, ancho in zip("ABC", [60, 60, 50]):
        ws.column_dimensions[col].width = ancho

    ws = wb.create_sheet("9 CONTROL DE CALIDAD")
    hdr(ws, 2, ["Control", "Descripción", "Resultado"])
    ent_ = "'2 DATOS DE ENTRADA'!"
    controles = [
        ("C1 Salario", "Salario mensual positivo", f"=IF({ent_}B5>0,\"OK\",\"ERROR\")"),
        ("C2 Fecha", "Fecha de liquidación posterior al 15/07/2023 (tabla de jornada completa)",
         f"=IF({ent_}B6>={par}A3,\"OK\",\"ERROR\")"),
        ("C3 Horas", "Ninguna hora negativa", f"=IF(MIN({ent_}B12:B18)>=0,\"OK\",\"ERROR\")"),
        ("C4 Divisor", "Horas mensuales positivas", "=IF('5 MOTOR DE CÁLCULO'!B4>0,\"OK\",\"ERROR\")"),
        ("C5 Recargo", "Recargo dominical dentro de la tabla (0 a 100 %)",
         "=IF(AND('5 MOTOR DE CÁLCULO'!B5>=0,'5 MOTOR DE CÁLCULO'!B5<=1),\"OK\",\"ERROR\")"),
        ("C6 Expediente", "ID de expediente no vacío", f"=IF(LEN({ent_}B3)>0,\"OK\",\"ERROR\")"),
    ]
    for i, (a, b, f) in enumerate(controles, start=3):
        ws.cell(i, 1, a)
        ws.cell(i, 2, b)
        ws.cell(i, 3, f)
    ws.conditional_formatting.add("C3:C8", CellIsRule(operator="equal", formula=['"OK"'], fill=OK_FILL))
    ws.conditional_formatting.add("C3:C8", CellIsRule(operator="equal", formula=['"ERROR"'], fill=ERR_FILL))
    ws.column_dimensions["A"].width = 18
    ws.column_dimensions["B"].width = 70
    ws.column_dimensions["C"].width = 14
    ws.protection.sheet = True

    ws = wb.create_sheet("10 HISTORIAL")
    hdr(ws, 1, ["Versión", "Fecha", "Cambio", "Responsable"])
    ws.append(["1.0", FECHA.isoformat(), "Versión institucional inicial con tablas de jornada y recargo verificadas en texto.", "ALIADO – equipo de automatización"])
    for col, ancho in zip("ABCD", [10, 14, 90, 30]):
        ws.column_dimensions[col].width = ancho

    wb.save(ruta)


if __name__ == "__main__":
    carpeta = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(carpeta, exist_ok=True)
    salida = os.path.join(carpeta, "ALIADO_LAB03_HorasExtrasRecargos_v1.0.xlsx")
    construir(salida)
    print(salida)
