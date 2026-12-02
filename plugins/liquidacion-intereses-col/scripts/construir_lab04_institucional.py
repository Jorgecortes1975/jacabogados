#!/usr/bin/env python3
"""Construye ALIADO_LAB04_IndemnizacionDespido_v1.0.xlsx (sin macros).

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

Fundamento: CST art. 64 modificado por la Ley 789 de 2002, texto leído en leyes.co (actualizado 01/12/2026):
  - Contrato a término indefinido, salario inferior a 10 SMMLV: 30 días de salario si el servicio no supera 1 año;
    luego 20 días adicionales por cada año subsiguiente y proporcionalmente por fracción.
  - Salario igual o superior a 10 SMMLV: 20 días si el servicio no supera 1 año; luego 15 días adicionales por año.
Convención de cálculo: año = días 360 / 360; día de salario = salario mensual / 30 (PENDIENTE de jurisprudencia).
Fuera de alcance: contrato a término fijo, régimen anterior a 1993, sanción moratoria (no incluida).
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
    ws["A2"] = "Indemnización por despido sin justa causa (L4)"
    ws["A2"].font = Font(bold=True, size=12)
    for i, (k, v) in enumerate([
        ("Código institucional", "ALIADO_LAB04_IndemnizacionDespido"), ("Versión", "1.0"),
        ("Fecha de última actualización", FECHA.isoformat()),
        ("Fecha de última verificación normativa", "2026-12-02 (CST art. 64 según Ley 789/2002, leyes.co)"),
        ("Estado operativo", "PENDIENTE_VERIFICACION"),
        ("Descripción", "Calcula la indemnización de un contrato a término indefinido terminado sin justa causa, según el salario frente a 10 SMMLV."),
    ], start=4):
        ws.cell(i, 1, k).font = Font(bold=True)
        ws.cell(i, 2, v)
    ws.column_dimensions["A"].width = 40
    ws.column_dimensions["B"].width = 100

    ws = wb.create_sheet("1 MANUAL DE USO")
    ws["A1"] = "Manual de uso"
    ws["A1"].font = Font(bold=True, size=12)
    for i, t in enumerate([
        "1. Escriba expediente, cliente, salario mensual, SMMLV del año de terminación, fecha de inicio y fecha de terminación en 2 DATOS DE ENTRADA.",
        "2. Solo aplica a contrato a término indefinido. Si el contrato es a término fijo o de obra, no use esta plantilla.",
        "3. Revise 9 CONTROL DE CALIDAD: todas las filas deben decir OK. Lea 6 RESULTADOS y 7 INFORME.",
        "Días del primer año: 30 si salario < 10 SMMLV; 20 si salario ≥ 10 SMMLV (con servicio hasta 1 año o más, según el texto del art. 64).",
        "Días adicionales: 20 (o 15) por cada año después del primero, proporcionalmente por fracción. Valor = salario / 30 × días totales.",
        "PENDIENTE: contrato a término fijo, régimen anterior a 1993 y sanción moratoria (no incluidos). Salario diario comercial = salario / 30 (convención).",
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
        ("SMMLV del año de terminación (pesos)", 877803, "#,##0"),
        ("Fecha de inicio del contrato", dt.date(2020, 1, 1), "yyyy-mm-dd"),
        ("Fecha de terminación", dt.date(2022, 12, 31), "yyyy-mm-dd"),
        ("Tipo de contrato", "INDEFINIDO", None),
    ], start=3):
        ws.cell(i, 1, k)
        c = ws.cell(i, 2, v)
        c.fill = FILL_IN
        if fmt:
            c.number_format = fmt
    dv = DataValidation(type="list", formula1='"INDEFINIDO,FIJO,OBRA"', allow_blank=False)
    ws.add_data_validation(dv)
    dv.add("B9")
    ws.column_dimensions["A"].width = 40
    ws.column_dimensions["B"].width = 26

    ws = wb.create_sheet("3 PARÁMETROS NORMATIVOS")
    hdr(ws, 1, ["Parámetro", "Valor", "Fuente", "Estado"])
    for i, f in enumerate([
        ("Umbral de salarios mínimos", 10, "CST art. 64 (leyes.co, 01/12/2026)", "VERIFICADO"),
        ("Días primer año (salario < umbral)", 30, "CST art. 64, literal a) num. 1", "VERIFICADO"),
        ("Días adicionales por año (salario < umbral)", 20, "CST art. 64, literal a) num. 2", "VERIFICADO"),
        ("Días primer año (salario ≥ umbral)", 20, "CST art. 64, literal b) num. 1", "VERIFICADO"),
        ("Días adicionales por año (salario ≥ umbral)", 15, "CST art. 64, literal b) num. 2", "VERIFICADO"),
        ("Días del mes (salario diario)", 30, "Convención de cálculo", "PENDIENTE"),
        ("Días del año (convención)", 360, "Convención de cálculo", "PENDIENTE"),
    ], start=2):
        for j, v in enumerate(f, start=1):
            c = ws.cell(i, j, v)
            if j == 4 and v == "PENDIENTE":
                c.fill = FILL_PEND
    ws.column_dimensions["A"].width = 44
    ws.column_dimensions["B"].width = 10
    ws.column_dimensions["C"].width = 56
    ws.column_dimensions["D"].width = 14

    ws = wb.create_sheet("4 BASE DE DATOS")
    ws["A1"] = "Sin base externa: los parámetros están en 3 PARÁMETROS NORMATIVOS."
    ws.column_dimensions["A"].width = 90

    ws = wb.create_sheet("5 MOTOR DE CÁLCULO")
    ws["A1"] = "Motor de cálculo — no editar (hoja protegida sin contraseña)"
    ws["A1"].font = Font(bold=True)
    ent = "'2 DATOS DE ENTRADA'!"
    par = "'3 PARÁMETROS NORMATIVOS'!"
    m = [
        ("Días de servicio (convención 30/360)", f"=(YEAR({ent}B8)-YEAR({ent}B7))*360+(MONTH({ent}B8)-MONTH({ent}B7))*30+(MIN(DAY({ent}B8),30)-MIN(DAY({ent}B7),30)+1)"),
        ("Años de servicio", f"=B3/{par}$B$8"),
        ("Umbral en pesos (10 SMMLV)", f"={par}$B$2*{ent}B6"),
        ("Régimen de salario", f"=IF({ent}B5<B5,\"MENOR\",\"MAYOR\")"),
        ("Días del primer año", f"=IF(B6=\"MENOR\",{par}$B$3,{par}$B$5)"),
        ("Días adicionales por año", f"=IF(B6=\"MENOR\",{par}$B$4,{par}$B$6)"),
        ("Días adicionales totales", f"=IF(B4>1,B8*(B4-1),0)"),
        ("Días de indemnización totales", "=B7+B9"),
        ("Salario diario (salario / 30)", f"={ent}B5/{par}$B$7"),
        ("Indemnización (pesos)", "=ROUND(B11*B10,2)"),
    ]
    for i, (k, f) in enumerate(m, start=3):
        ws.cell(i, 1, k)
        c = ws.cell(i, 2, f)
        c.fill = FILL_AUTO
    ws.column_dimensions["A"].width = 42
    ws.column_dimensions["B"].width = 22
    ws.protection.sheet = True

    ws = wb.create_sheet("6 RESULTADOS")
    ws["A1"] = "Resultados"
    ws["A1"].font = Font(bold=True)
    mot = "'5 MOTOR DE CÁLCULO'!"
    filas = [
        ("Años de servicio", f"={mot}B4", "0.00"),
        ("Régimen de salario (MENOR o MAYOR que 10 SMMLV)", f"={mot}B6", "@"),
        ("Días de indemnización", f"={mot}B10", "0"),
        ("Indemnización por despido (pesos)", f"={mot}B12", "#,##0.00"),
        ("Estado de controles", "=IF(COUNTIF('9 CONTROL DE CALIDAD'!C3:C8,\"ERROR\")=0,\"OK\",\"REVISAR\")", "@"),
    ]
    for i, (k, f, fmt) in enumerate(filas, start=3):
        ws.cell(i, 1, k).font = Font(bold=True)
        c = ws.cell(i, 2, f)
        c.fill = FILL_AUTO
        c.number_format = fmt
    ws.column_dimensions["A"].width = 48
    ws.column_dimensions["B"].width = 22
    ws.protection.sheet = True

    ws = wb.create_sheet("7 INFORME")
    ws["A1"] = ("=\"Expediente \"&'2 DATOS DE ENTRADA'!B3&\": indemnización $\"&TEXT('6 RESULTADOS'!B6,\"#,##0.00\")"
                "&\" por \"&TEXT('6 RESULTADOS'!B3,\"0\")&\" días (\"&'6 RESULTADOS'!B4&\"). Controles: \"&'6 RESULTADOS'!B7&\".\"")
    ws["A3"] = "Advertencia: excluye contrato a término fijo, régimen anterior a 1993 y sanción moratoria."
    ws.column_dimensions["A"].width = 130

    ws = wb.create_sheet("8 FUENTES OFICIALES")
    hdr(ws, 1, ["Norma", "Contenido", "Estado"])
    for i, f in enumerate([
        ("CST art. 64 (Ley 789 de 2002, art. 28)", "30/20 días y 20/15 días por año, según 10 SMMLV", "VERIFICADO (leyes.co, 01/12/2026)"),
        ("Jurisprudencia sobre salario diario (÷30) y fracciones de año", "Convenciones de cálculo", "PENDIENTE"),
        ("Régimen anterior a 1993 (art. 6 Ley 50 de 1990)", "45/15 días", "FUERA DE ALCANCE"),
    ], start=2):
        for j, v in enumerate(f, start=1):
            ws.cell(i, j, v).alignment = Alignment(wrap_text=True, vertical="top")
    for col, ancho in zip("ABC", [50, 55, 40]):
        ws.column_dimensions[col].width = ancho

    ws = wb.create_sheet("9 CONTROL DE CALIDAD")
    hdr(ws, 2, ["Control", "Descripción", "Resultado"])
    ctrl = [
        ("C1 Fechas", "Terminación posterior o igual al inicio", f"=IF({ent}B8>={ent}B7,\"OK\",\"ERROR\")"),
        ("C2 Salario", "Salario y SMMLV positivos", f"=IF(AND({ent}B5>0,{ent}B6>0),\"OK\",\"ERROR\")"),
        ("C3 Tipo", "Solo contrato a término indefinido", f"=IF({ent}B9=\"INDEFINIDO\",\"OK\",\"ERROR\")"),
        ("C4 Días", "Días de servicio no negativos", f"=IF({mot}B3>=0,\"OK\",\"ERROR\")"),
        ("C5 Expediente", "ID de expediente no vacío", f"=IF(LEN({ent}B3)>0,\"OK\",\"ERROR\")"),
        ("C6 Valor", "Indemnización no negativa", f"=IF({mot}B12>=0,\"OK\",\"ERROR\")"),
    ]
    for i, (a, b, f) in enumerate(ctrl, start=3):
        ws.cell(i, 1, a); ws.cell(i, 2, b); ws.cell(i, 3, f)
    ws.column_dimensions["A"].width = 16
    ws.column_dimensions["B"].width = 56
    ws.column_dimensions["C"].width = 14
    ws.protection.sheet = True

    ws = wb.create_sheet("10 HISTORIAL")
    hdr(ws, 1, ["Versión", "Fecha", "Cambio", "Responsable"])
    ws.append(["1.0", FECHA.isoformat(), "Versión institucional: incluye el umbral de 10 SMMLV y el caso de un año o menos, según el texto del art. 64.", "ALIADO – equipo de automatización"])
    for col, ancho in zip("ABCD", [10, 14, 90, 30]):
        ws.column_dimensions[col].width = ancho
    wb.save(ruta)


if __name__ == "__main__":
    carpeta = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(carpeta, exist_ok=True)
    salida = os.path.join(carpeta, "ALIADO_LAB04_IndemnizacionDespido_v1.0.xlsx")
    construir(salida)
    print(salida)
