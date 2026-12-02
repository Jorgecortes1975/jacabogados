#!/usr/bin/env python3
"""Construye ALIADO_LAB01_ComprobanteNomina_v1.0.xlsx (sin macros).

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

Devengados: salario proporcional a los días pagados (base 30) y auxilio de transporte ingresado por el usuario.
Deducciones del trabajador: salud y pensión al porcentaje de 3 PARÁMETROS NORMATIVOS (4 % tomado de la
plantilla original; PENDIENTE de texto oficial). PENDIENTE: IBC mínimo (1 SMMLV) y máximo (25 SMMLV);
condición del auxilio de transporte (salario no superior a 2 SMMLV) y su valor del año.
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
    ws["A2"] = "Comprobante de nómina (L1)"
    ws["A2"].font = Font(bold=True, size=12)
    for i, (k, v) in enumerate([
        ("Código institucional", "ALIADO_LAB01_ComprobanteNomina"), ("Versión", "1.0"),
        ("Fecha de última actualización", FECHA.isoformat()),
        ("Fecha de última verificación normativa", "PENDIENTE (porcentajes de salud y pensión; IBC; auxilio de transporte)"),
        ("Estado operativo", "PENDIENTE_VERIFICACION"),
        ("Descripción", "Calcula devengados, deducciones del trabajador y neto a pagar de un periodo de nómina."),
    ], start=4):
        ws.cell(i, 1, k).font = Font(bold=True)
        ws.cell(i, 2, v)
    ws.column_dimensions["A"].width = 40
    ws.column_dimensions["B"].width = 100

    ws = wb.create_sheet("1 MANUAL DE USO")
    ws["A1"] = "Manual de uso"
    ws["A1"].font = Font(bold=True, size=12)
    for i, t in enumerate([
        "1. Escriba expediente, cliente, salario mensual, días pagados, auxilio de transporte mensual (0 si no aplica) y los porcentajes de salud y pensión.",
        "2. Revise 9 CONTROL DE CALIDAD: todas las filas deben decir OK. Lea 6 RESULTADOS y 7 INFORME.",
        "Salario del periodo = salario / 30 × días. Auxilio del periodo = auxilio / 30 × días. Salud y pensión = salario del periodo × porcentaje.",
        "PENDIENTE: porcentajes de salud y pensión (el 4 % viene de la plantilla original); IBC mínimo y máximo; condición del auxilio (salario ≤ 2 SMMLV) y su valor del año.",
        "No sustituye la verificación del abogado responsable.",
    ], start=3):
        ws.cell(i, 1, t).alignment = Alignment(wrap_text=True)
    ws.column_dimensions["A"].width = 130

    ws = wb.create_sheet("2 DATOS DE ENTRADA")
    ws["A1"] = "Datos de entrada (celdas amarillas)"
    ws["A1"].font = Font(bold=True)
    for i, (k, v, fmt) in enumerate([
        ("ID de expediente", "EXP-EJEMPLO-001", None), ("ID de cliente", "CLI-EJEMPLO-001", None),
        ("Salario mensual (pesos)", 2000000, "#,##0"), ("Días pagados", 30, "0"),
        ("Auxilio de transporte mensual (pesos; 0 si no aplica)", 200000, "#,##0"),
    ], start=3):
        ws.cell(i, 1, k)
        c = ws.cell(i, 2, v)
        c.fill = FILL_IN
        if fmt:
            c.number_format = fmt
    dv = DataValidation(type="whole", operator="between", formula1="0", formula2="30")
    ws.add_data_validation(dv)
    dv.add("B6")
    ws.column_dimensions["A"].width = 52
    ws.column_dimensions["B"].width = 26

    ws = wb.create_sheet("3 PARÁMETROS NORMATIVOS")
    hdr(ws, 1, ["Parámetro", "Valor", "Fuente", "Estado"])
    for i, f in enumerate([
        ("Días base del mes", 30, "Convención de cálculo", "PENDIENTE"),
        ("Porcentaje de salud del trabajador", 0.04, "Plantilla original L1; texto oficial no leído", "PENDIENTE"),
        ("Porcentaje de pensión del trabajador", 0.04, "Plantilla original L1; texto oficial no leído", "PENDIENTE"),
    ], start=2):
        for j, v in enumerate(f, start=1):
            c = ws.cell(i, j, v)
            if j == 4:
                c.fill = FILL_PEND
    ws.column_dimensions["A"].width = 40
    ws.column_dimensions["B"].width = 10
    ws.column_dimensions["C"].width = 52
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
        ("Salario del periodo", f"=ROUND({ent}B5/{par}$B$2*{ent}B6,2)"),
        ("Auxilio del periodo", f"=ROUND({ent}B7/{par}$B$2*{ent}B6,2)"),
        ("Devengado", "=B3+B4"),
        ("Salud del trabajador", f"=ROUND(B3*{par}$B$3,2)"),
        ("Pensión del trabajador", f"=ROUND(B3*{par}$B$4,2)"),
        ("Deducciones", "=B6+B7"),
        ("Neto a pagar", "=ROUND(B5-B8,2)"),
    ]
    for i, (k, f) in enumerate(m, start=3):
        ws.cell(i, 1, k)
        c = ws.cell(i, 2, f)
        c.fill = FILL_AUTO
    ws.column_dimensions["A"].width = 32
    ws.column_dimensions["B"].width = 22
    ws.protection.sheet = True

    ws = wb.create_sheet("6 RESULTADOS")
    ws["A1"] = "Resultados"
    ws["A1"].font = Font(bold=True)
    mot = "'5 MOTOR DE CÁLCULO'!"
    filas = [
        ("Devengado (pesos)", f"={mot}B5"),
        ("Salud del trabajador (pesos)", f"={mot}B6"),
        ("Pensión del trabajador (pesos)", f"={mot}B7"),
        ("Neto a pagar (pesos)", f"={mot}B9"),
        ("Estado de controles", "=IF(COUNTIF('9 CONTROL DE CALIDAD'!C3:C7,\"ERROR\")=0,\"OK\",\"REVISAR\")"),
    ]
    for i, (k, f) in enumerate(filas, start=3):
        ws.cell(i, 1, k).font = Font(bold=True)
        c = ws.cell(i, 2, f)
        c.fill = FILL_AUTO
        c.number_format = "#,##0.00" if i < 7 else "@"
    ws.column_dimensions["A"].width = 36
    ws.column_dimensions["B"].width = 22
    ws.protection.sheet = True

    ws = wb.create_sheet("7 INFORME")
    ws["A1"] = ("=\"Expediente \"&'2 DATOS DE ENTRADA'!B3&\": devengado $\"&TEXT('6 RESULTADOS'!B3,\"#,##0.00\")"
                "&\". Deducciones: salud $\"&TEXT('6 RESULTADOS'!B4,\"#,##0.00\")&\" y pensión $\"&TEXT('6 RESULTADOS'!B5,\"#,##0.00\")"
                "&\". Neto: $\"&TEXT('6 RESULTADOS'!B6,\"#,##0.00\")&\". Controles: \"&'6 RESULTADOS'!B7&\".\"")
    ws["A3"] = "Advertencia: porcentajes de salud y pensión, IBC y condición del auxilio PENDIENTES de verificación."
    ws.column_dimensions["A"].width = 130

    ws = wb.create_sheet("8 FUENTES OFICIALES")
    hdr(ws, 1, ["Fuente", "Uso", "Estado"])
    for i, f in enumerate([
        ("Plantilla original L1 (tercero)", "Porcentaje 4 % y estructura", "No es fuente oficial"),
        ("Ley 100 de 1993 (salud y pensión, IBC)", "Porcentajes y topes", "PENDIENTE: texto no leído"),
        ("Decreto del salario mínimo y auxilio de transporte del año", "Valor del auxilio", "PENDIENTE"),
    ], start=2):
        for j, v in enumerate(f, start=1):
            ws.cell(i, j, v).alignment = Alignment(wrap_text=True, vertical="top")
    for col, ancho in zip("ABC", [55, 50, 36]):
        ws.column_dimensions[col].width = ancho

    ws = wb.create_sheet("9 CONTROL DE CALIDAD")
    hdr(ws, 2, ["Control", "Descripción", "Resultado"])
    ctrl = [
        ("C1 Salario", "Salario mensual positivo", f"=IF({ent}B5>0,\"OK\",\"ERROR\")"),
        ("C2 Días", "Días pagados entre 0 y 30", f"=IF(AND({ent}B6>=0,{ent}B6<=30),\"OK\",\"ERROR\")"),
        ("C3 Auxilio", "Auxilio no negativo", f"=IF({ent}B7>=0,\"OK\",\"ERROR\")"),
        ("C4 Neto", "Neto no negativo", f"=IF({mot}B9>=0,\"OK\",\"ERROR\")"),
        ("C5 Expediente", "ID de expediente no vacío", f"=IF(LEN({ent}B3)>0,\"OK\",\"ERROR\")"),
    ]
    for i, (a, b, f) in enumerate(ctrl, start=3):
        ws.cell(i, 1, a); ws.cell(i, 2, b); ws.cell(i, 3, f)
    ws.column_dimensions["A"].width = 16
    ws.column_dimensions["B"].width = 50
    ws.column_dimensions["C"].width = 14
    ws.protection.sheet = True

    ws = wb.create_sheet("10 HISTORIAL")
    hdr(ws, 1, ["Versión", "Fecha", "Cambio", "Responsable"])
    ws.append(["1.0", FECHA.isoformat(), "Versión institucional inicial; porcentajes y condiciones marcados como pendientes.", "ALIADO – equipo de automatización"])
    for col, ancho in zip("ABCD", [10, 14, 90, 30]):
        ws.column_dimensions[col].width = ancho
    wb.save(ruta)


if __name__ == "__main__":
    carpeta = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(carpeta, exist_ok=True)
    salida = os.path.join(carpeta, "ALIADO_LAB01_ComprobanteNomina_v1.0.xlsx")
    construir(salida)
    print(salida)
