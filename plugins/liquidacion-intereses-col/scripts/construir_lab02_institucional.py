#!/usr/bin/env python3
"""Construye ALIADO_LAB02_LiquidacionPrestaciones_v1.0.xlsx (sin macros).

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

Fundamento verificado en texto (leyes.co, actualizado 01/12/2026):
  - CST art. 249: cesantía de un mes de salario por año, proporcional por fracción.
  - CST art. 306: prima de 30 días de salario por año, proporcional por tiempo trabajado.
  - CST art. 186: 15 días hábiles de vacaciones por año de servicio (salario/720 por día de 360).
PENDIENTE: intereses del 12 % sobre cesantías (Ley 52 de 1975, texto no leído); base del auxilio de
transporte en cesantías y prima (Ley 1 de 1963, no leída); convención de 360 días.
Cesantías y prima sobre salario más auxilio; vacaciones solo sobre salario.
"""
import datetime as dt, os, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

INSTITUCION = "ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S."
FECHA = dt.date(2026, 12, 2)
FILL_IN = PatternFill("solid", fgColor="FFF2CC")
FILL_AUTO = PatternFill("solid", fgColor="E7E6E6")
FILL_PEND = PatternFill("solid", fgColor="F8CBAD")
FILL_HDR = PatternFill("solid", fgColor="1F3864")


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
    ws["A2"] = "Liquidación de prestaciones sociales por periodo (L2)"
    ws["A2"].font = Font(bold=True, size=12)
    for i, (k, v) in enumerate([
        ("Código institucional", "ALIADO_LAB02_LiquidacionPrestaciones"), ("Versión", "1.0"),
        ("Fecha de última actualización", FECHA.isoformat()),
        ("Fecha de última verificación normativa", "2026-12-02 (CST arts. 186, 249 y 306); Ley 52/1975 PENDIENTE"),
        ("Estado operativo", "PENDIENTE_VERIFICACION"),
        ("Descripción", "Calcula cesantías, intereses, prima y vacaciones de un periodo de contrato, con convención de 360 días."),
    ], start=4):
        ws.cell(i, 1, k).font = Font(bold=True)
        ws.cell(i, 2, v)
    ws.column_dimensions["A"].width = 40
    ws.column_dimensions["B"].width = 100

    ws = wb.create_sheet("1 MANUAL DE USO")
    ws["A1"] = "Manual de uso"
    ws["A1"].font = Font(bold=True, size=12)
    for i, t in enumerate([
        "1. Escriba expediente, cliente, salario mensual, auxilio de transporte mensual, fecha de inicio y fecha de terminación en 2 DATOS DE ENTRADA.",
        "2. Revise 9 CONTROL DE CALIDAD: todas las filas deben decir OK. Lea 6 RESULTADOS y 7 INFORME.",
        "Cesantías = prima = (salario + auxilio) × días / 360. Intereses = cesantías × días × 12 % / 360. Vacaciones = salario × días / 720.",
        "PENDIENTE: 12 % de intereses (Ley 52/1975); auxilio en cesantías y prima (Ley 1/1963); convención de 360 días. No sustituye la verificación del abogado responsable.",
    ], start=3):
        ws.cell(i, 1, t).alignment = Alignment(wrap_text=True)
    ws.column_dimensions["A"].width = 130

    ws = wb.create_sheet("2 DATOS DE ENTRADA")
    ws["A1"] = "Datos de entrada (celdas amarillas)"
    ws["A1"].font = Font(bold=True)
    for i, (k, v, fmt) in enumerate([
        ("ID de expediente", "EXP-EJEMPLO-001", None), ("ID de cliente", "CLI-EJEMPLO-001", None),
        ("Salario mensual (pesos)", 1000000, "#,##0"), ("Auxilio de transporte mensual (pesos)", 0, "#,##0"),
        ("Fecha de inicio del periodo", dt.date(2026, 1, 1), "yyyy-mm-dd"),
        ("Fecha de terminación del periodo", dt.date(2026, 12, 31), "yyyy-mm-dd"),
    ], start=3):
        ws.cell(i, 1, k)
        c = ws.cell(i, 2, v)
        c.fill = FILL_IN
        if fmt:
            c.number_format = fmt
    ws.column_dimensions["A"].width = 40
    ws.column_dimensions["B"].width = 26

    ws = wb.create_sheet("3 PARÁMETROS NORMATIVOS")
    hdr(ws, 1, ["Parámetro", "Valor", "Fuente", "Estado"])
    for i, f in enumerate([
        ("Días de cesantía y prima por año (base 360)", 360, "CST arts. 249 y 306 (convención de 360 días)", "PENDIENTE"),
        ("Intereses sobre cesantías (anual)", 0.12, "Ley 52 de 1975 (no leída en texto)", "PENDIENTE"),
        ("Divisor de vacaciones (días por año)", 720, "CST art. 186: 15 días por año sobre salario", "VERIFICADO"),
    ], start=2):
        for j, v in enumerate(f, start=1):
            c = ws.cell(i, j, v)
            if j == 4 and v == "PENDIENTE":
                c.fill = FILL_PEND
    ws.column_dimensions["A"].width = 44
    ws.column_dimensions["B"].width = 10
    ws.column_dimensions["C"].width = 54
    ws.column_dimensions["D"].width = 14

    ws = wb.create_sheet("4 BASE DE DATOS")
    ws["A1"] = "Sin base externa: parámetros en 3 PARÁMETROS NORMATIVOS."
    ws.column_dimensions["A"].width = 80

    ws = wb.create_sheet("5 MOTOR DE CÁLCULO")
    ws["A1"] = "Motor de cálculo — no editar (hoja protegida sin contraseña)"
    ws["A1"].font = Font(bold=True)
    ent = "'2 DATOS DE ENTRADA'!"
    par = "'3 PARÁMETROS NORMATIVOS'!"
    m = [
        ("Días del periodo (30/360)", f"=(YEAR({ent}B8)-YEAR({ent}B7))*360+(MONTH({ent}B8)-MONTH({ent}B7))*30+(MIN(DAY({ent}B8),30)-MIN(DAY({ent}B7),30)+1)"),
        ("Base de cesantía y prima (salario + auxilio)", f"={ent}B5+{ent}B6"),
        ("Cesantías", f"=ROUND(B4*B3/{par}$B$2,0)"),
        ("Intereses sobre cesantías", f"=ROUND(B5*B3*{par}$B$3/{par}$B$2,0)"),
        ("Prima", "=B5"),
        ("Vacaciones (solo salario)", f"=ROUND({ent}B5*B3/{par}$B$4,0)"),
    ]
    for i, (k, f) in enumerate(m, start=3):
        ws.cell(i, 1, k)
        c = ws.cell(i, 2, f)
        c.fill = FILL_AUTO
    ws.column_dimensions["A"].width = 46
    ws.column_dimensions["B"].width = 22
    ws.protection.sheet = True

    ws = wb.create_sheet("6 RESULTADOS")
    ws["A1"] = "Resultados"
    ws["A1"].font = Font(bold=True)
    mot = "'5 MOTOR DE CÁLCULO'!"
    filas = [
        ("Días del periodo", f"={mot}B3", "0"),
        ("Cesantías (pesos)", f"={mot}B5", "#,##0"),
        ("Intereses sobre cesantías (pesos)", f"={mot}B6", "#,##0"),
        ("Prima (pesos)", f"={mot}B7", "#,##0"),
        ("Vacaciones (pesos)", f"={mot}B8", "#,##0"),
        ("Total (pesos)", "=SUM(B4:B7)", "#,##0"),
        ("Estado de controles", "=IF(COUNTIF('9 CONTROL DE CALIDAD'!C3:C7,\"ERROR\")=0,\"OK\",\"REVISAR\")", "@"),
    ]
    for i, (k, f, fmt) in enumerate(filas, start=3):
        ws.cell(i, 1, k).font = Font(bold=True)
        c = ws.cell(i, 2, f)
        c.fill = FILL_AUTO
        c.number_format = fmt
    ws.column_dimensions["A"].width = 40
    ws.column_dimensions["B"].width = 22
    ws.protection.sheet = True

    ws = wb.create_sheet("7 INFORME")
    ws["A1"] = ("=\"Expediente \"&'2 DATOS DE ENTRADA'!B3&\": \"&'6 RESULTADOS'!B3&\" días. Total prestaciones $\"&TEXT('6 RESULTADOS'!B8,\"#,##0\")"
                "&\". Controles: \"&'6 RESULTADOS'!B9&\".\"")
    ws["A3"] = "Advertencia: intereses del 12 %, base del auxilio y convención de 360 días PENDIENTES de verificación."
    ws.column_dimensions["A"].width = 130

    ws = wb.create_sheet("8 FUENTES OFICIALES")
    hdr(ws, 1, ["Norma", "Contenido", "Estado"])
    for i, f in enumerate([
        ("CST art. 249", "Cesantía de un mes por año, proporcional", "VERIFICADO (leyes.co, 17/11/2026)"),
        ("CST art. 306", "Prima de 30 días por año, proporcional", "VERIFICADO (leyes.co, 01/12/2026)"),
        ("CST art. 186", "15 días hábiles de vacaciones por año", "VERIFICADO (leyes.co, 01/12/2026)"),
        ("Ley 52 de 1975", "Intereses 12 % sobre cesantías", "PENDIENTE"),
        ("Ley 1 de 1963", "Base del auxilio de transporte en cesantías y prima", "PENDIENTE"),
    ], start=2):
        for j, v in enumerate(f, start=1):
            ws.cell(i, j, v).alignment = Alignment(wrap_text=True, vertical="top")
    for col, ancho in zip("ABC", [30, 55, 36]):
        ws.column_dimensions[col].width = ancho

    ws = wb.create_sheet("9 CONTROL DE CALIDAD")
    hdr(ws, 2, ["Control", "Descripción", "Resultado"])
    ctrl = [
        ("C1 Fechas", "Terminación posterior o igual al inicio", f"=IF({ent}B8>={ent}B7,\"OK\",\"ERROR\")"),
        ("C2 Salario", "Salario positivo y auxilio no negativo", f"=IF(AND({ent}B5>0,{ent}B6>=0),\"OK\",\"ERROR\")"),
        ("C3 Días", "Periodo no mayor a 360 días (un año)", f"=IF('5 MOTOR DE CÁLCULO'!B3<=360,\"OK\",\"ERROR\")"),
        ("C4 Días", "Días no negativos", "=IF('5 MOTOR DE CÁLCULO'!B3>=0,\"OK\",\"ERROR\")"),
        ("C5 Expediente", "ID de expediente no vacío", f"=IF(LEN({ent}B3)>0,\"OK\",\"ERROR\")"),
    ]
    for i, (a, b, f) in enumerate(ctrl, start=3):
        ws.cell(i, 1, a); ws.cell(i, 2, b); ws.cell(i, 3, f)
    ws.column_dimensions["A"].width = 16
    ws.column_dimensions["B"].width = 52
    ws.column_dimensions["C"].width = 14
    ws.protection.sheet = True

    ws = wb.create_sheet("10 HISTORIAL")
    hdr(ws, 1, ["Versión", "Fecha", "Cambio", "Responsable"])
    ws.append(["1.0", FECHA.isoformat(), "Versión institucional: días 30/360 (sin el conteo de 31 días de la plantilla original).", "ALIADO – equipo de automatización"])
    for col, ancho in zip("ABCD", [10, 14, 90, 30]):
        ws.column_dimensions[col].width = ancho
    wb.save(ruta)


if __name__ == "__main__":
    carpeta = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(carpeta, exist_ok=True)
    salida = os.path.join(carpeta, "ALIADO_LAB02_LiquidacionPrestaciones_v1.0.xlsx")
    construir(salida)
    print(salida)
