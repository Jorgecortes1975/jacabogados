#!/usr/bin/env python3
"""Construye ALIADO_LAB05_PrestacionesIPC_v1.0.xlsx (sin macros).

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

Salario indexado por incremento anual de precios (diciembre a diciembre, DANE, serie de empalme
del repositorio) y prestaciones de cada año: cesantías = salario/12; intereses = 12 % de cesantías;
prima = cesantías; vacaciones = prima/2 (criterio de la plantilla L5, validado en la revisión previa).
Pendiente: fundamento normativo del 12 % (Ley 52 de 1975) y regla para fracciones de año.
"""
import csv, datetime as dt, os, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

INSTITUCION = "ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S."
FECHA = dt.date(2026, 12, 2)
FILL_IN = PatternFill("solid", fgColor="FFF2CC")
FILL_AUTO = PatternFill("solid", fgColor="E7E6E6")
FILL_PEND = PatternFill("solid", fgColor="F8CBAD")
FILL_HDR = PatternFill("solid", fgColor="1F3864")
ANIOS = list(range(2020, 2026))  # 2020 solo como base del primer incremento


def hdr(ws, fila, cols):
    for j, c in enumerate(cols, start=1):
        cell = ws.cell(fila, j, c)
        cell.fill = FILL_HDR
        cell.font = Font(bold=True, color="FFFFFF")
        cell.alignment = Alignment(wrap_text=True, vertical="center")


def indice_dic(ruta):
    idx = {}
    with open(ruta, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            idx[(int(r["anio"]), int(r["mes_num"]))] = float(r["ipc_total"])
    return {a: idx[(a, 12)] for a in ANIOS}


def construir(ruta, indice):
    wb = Workbook()
    wb.remove(wb.active)
    ws = wb.create_sheet("0 PORTADA")
    ws["A1"] = INSTITUCION
    ws["A1"].font = Font(bold=True, size=13, color="1F3864")
    ws["A2"] = "Salarios y prestaciones dejados de percibir — incremento por inflación (L5)"
    ws["A2"].font = Font(bold=True, size=12)
    for i, (k, v) in enumerate([
        ("Código institucional", "ALIADO_LAB05_PrestacionesIPC"), ("Versión", "1.0"),
        ("Fecha de última actualización", FECHA.isoformat()),
        ("Fecha de última verificación normativa", "Índice DANE del repositorio (2003-2026); normas laborales PENDIENTES"),
        ("Estado operativo", "PENDIENTE_VERIFICACION"),
        ("Descripción", "Indexa un salario con el IPC de diciembre a diciembre y calcula las prestaciones de cada año completo."),
    ], start=4):
        ws.cell(i, 1, k).font = Font(bold=True)
        ws.cell(i, 2, v)
    ws.column_dimensions["A"].width = 40
    ws.column_dimensions["B"].width = 100

    ws = wb.create_sheet("1 MANUAL DE USO")
    ws["A1"] = "Manual de uso"
    ws["A1"].font = Font(bold=True, size=12)
    for i, t in enumerate([
        "1. Escriba expediente, cliente, año del salario base, salario de ese año y año final (2021 a 2025).",
        "2. Revise 9 CONTROL DE CALIDAD: todas las filas deben decir OK.",
        "3. Lea 6 RESULTADOS y 7 INFORME.",
        "Incremento del año t = IPC diciembre t / IPC diciembre t−1 − 1. Salario del año t = salario base × producto de (1 + incremento) desde el año siguiente al base hasta t.",
        "PENDIENTE: el 12 % de intereses (Ley 52 de 1975) y la regla para fracciones de año no están verificadas en texto oficial.",
        "No sustituye la verificación del abogado responsable.",
    ], start=3):
        ws.cell(i, 1, t).alignment = Alignment(wrap_text=True)
    ws.column_dimensions["A"].width = 130

    ws = wb.create_sheet("2 DATOS DE ENTRADA")
    ws["A1"] = "Datos de entrada (celdas amarillas)"
    ws["A1"].font = Font(bold=True)
    for i, (k, v, fmt) in enumerate([
        ("ID de expediente", "EXP-EJEMPLO-001", None), ("ID de cliente", "CLI-EJEMPLO-001", None),
        ("Año del salario base", 2020, "0"), ("Salario en el año base (pesos)", 1000000, "#,##0"),
        ("Año final de liquidación", 2025, "0"),
    ], start=3):
        ws.cell(i, 1, k)
        c = ws.cell(i, 2, v)
        c.fill = FILL_IN
        if fmt:
            c.number_format = fmt
    dv = DataValidation(type="whole", operator="between", formula1="2021", formula2="2025")
    ws.add_data_validation(dv)
    dv.add("B5")
    dv.add("B7")
    ws.column_dimensions["A"].width = 34
    ws.column_dimensions["B"].width = 26

    ws = wb.create_sheet("3 PARÁMETROS NORMATIVOS")
    hdr(ws, 1, ["Parámetro", "Valor", "Fuente", "Estado"])
    for i, f in enumerate([
        ("Meses del año", 12, "Convención de cálculo", "VERIFICADO"),
        ("Intereses sobre cesantías", 0.12, "Ley 52 de 1975 (no leída en texto)", "PENDIENTE"),
        ("Divisor de vacaciones sobre prima", 2, "Criterio de la plantilla L5 (validado en revisión previa)", "PENDIENTE"),
    ], start=2):
        for j, v in enumerate(f, start=1):
            c = ws.cell(i, j, v)
            if j == 4 and v == "PENDIENTE":
                c.fill = FILL_PEND
    ws.column_dimensions["A"].width = 36
    ws.column_dimensions["B"].width = 10
    ws.column_dimensions["C"].width = 62
    ws.column_dimensions["D"].width = 14

    ws = wb.create_sheet("4 BASE DE DATOS")
    hdr(ws, 1, ["Año", "IPC total diciembre (DANE)"])
    for i, a in enumerate(ANIOS, start=2):
        ws.cell(i, 1, a)
        ws.cell(i, 2, indice[a])
    ws["D1"] = "Fuente: datos/ipc_dane_2003_2026.csv (DANE, serie de empalme 2003-2026)"
    ws.column_dimensions["A"].width = 10
    ws.column_dimensions["B"].width = 28

    ws = wb.create_sheet("5 MOTOR DE CÁLCULO")
    ws["A1"] = "Motor de cálculo — no editar (hoja protegida sin contraseña)"
    ws["A1"].font = Font(bold=True)
    ent = "'2 DATOS DE ENTRADA'!"
    par = "'3 PARÁMETROS NORMATIVOS'!"
    hdr(ws, 3, ["Año", "IPC diciembre", "Incremento anual", "Factor acumulado", "Salario del año", "Cesantías", "Intereses (12 %)", "Prima", "Vacaciones"])
    for k, a in enumerate(ANIOS):
        r = 4 + k
        ws.cell(r, 1, a)
        ws.cell(r, 2, f"='4 BASE DE DATOS'!B{2 + k}")
        if k == 0:
            ws.cell(r, 3, "")
            ws.cell(r, 4, f"=IF(A{r}<={ent}$B$5,1,\"\")")
        else:
            ws.cell(r, 3, f"=B{r}/B{r-1}-1")
            ws.cell(r, 4, f"=IF(A{r}<={ent}$B$5,1,IF(A{r}<={ent}$B$7,D{r-1}*(1+C{r}),\"\"))")
        ws.cell(r, 5, f"=IF(D{r}=\"\",\"\",ROUND({ent}$B$6*D{r},0))")
        ws.cell(r, 6, f"=IF(OR(E{r}=\"\",A{r}<={ent}$B$5),\"\",ROUND(E{r}/{par}$B$2,0))")
        ws.cell(r, 7, f"=IF(F{r}=\"\",\"\",ROUND(F{r}*{par}$B$3,0))")
        ws.cell(r, 8, f"=IF(F{r}=\"\",\"\",F{r})")
        ws.cell(r, 9, f"=IF(H{r}=\"\",\"\",ROUND(H{r}/{par}$B$4,0))")
        for j in range(1, 10):
            ws.cell(r, j).fill = FILL_AUTO
    ws.column_dimensions["A"].width = 10
    for col in "BCDEFGHI":
        ws.column_dimensions[col].width = 18
    ws.protection.sheet = True
    last = 4 + len(ANIOS) - 1

    ws = wb.create_sheet("6 RESULTADOS")
    ws["A1"] = "Resultados"
    ws["A1"].font = Font(bold=True)
    m = "'5 MOTOR DE CÁLCULO'!"
    filas = [
        ("Salario del año final (pesos)", f"=INDEX({m}E4:E{last},MATCH({ent}B7,{m}A4:A{last},0))"),
        ("Total de cesantías del periodo (pesos)", f"=SUM({m}F4:F{last})"),
        ("Total de intereses sobre cesantías (pesos)", f"=SUM({m}G4:G{last})"),
        ("Total de prima (pesos)", f"=SUM({m}H4:H{last})"),
        ("Total de vacaciones (pesos)", f"=SUM({m}I4:I{last})"),
        ("Estado de controles", "=IF(COUNTIF('9 CONTROL DE CALIDAD'!C3:C7,\"ERROR\")=0,\"OK\",\"REVISAR\")"),
    ]
    for i, (k, f) in enumerate(filas, start=3):
        ws.cell(i, 1, k).font = Font(bold=True)
        c = ws.cell(i, 2, f)
        c.fill = FILL_AUTO
        c.number_format = "#,##0"
    ws.column_dimensions["A"].width = 46
    ws.column_dimensions["B"].width = 22
    ws.protection.sheet = True

    ws = wb.create_sheet("7 INFORME")
    ws["A1"] = ("=\"Expediente \"&'2 DATOS DE ENTRADA'!B3&\": salario base $\"&TEXT('2 DATOS DE ENTRADA'!B6,\"#,##0\")"
                "&\" del año \"&'2 DATOS DE ENTRADA'!B5&\"; salario final $\"&TEXT('6 RESULTADOS'!B3,\"#,##0\")"
                "&\". Controles: \"&'6 RESULTADOS'!B8&\".\"")
    ws["A3"] = "Advertencia: el 12 % de intereses (Ley 52 de 1975) y la regla para fracciones de año están PENDIENTES."
    ws.column_dimensions["A"].width = 130

    ws = wb.create_sheet("8 FUENTES OFICIALES")
    hdr(ws, 1, ["Fuente", "Uso", "Estado"])
    for i, f in enumerate([
        ("DANE, IPC serie de empalme 2003-2026 (archivo del repositorio)", "Incremento anual diciembre a diciembre", "VERIFICADO: incrementos 2021-2025 coinciden con la revisión de L5"),
        ("Ley 52 de 1975", "Intereses del 12 % sobre cesantías", "PENDIENTE: texto no leído"),
        ("CST arts. 249 y 306, y 186", "Cesantías, prima y vacaciones", "VERIFICADO en texto (leyes.co, 01/12/2026) para la base mensual y anual"),
    ], start=2):
        for j, v in enumerate(f, start=1):
            ws.cell(i, j, v).alignment = Alignment(wrap_text=True, vertical="top")
    for col, ancho in zip("ABC", [60, 40, 60]):
        ws.column_dimensions[col].width = ancho

    ws = wb.create_sheet("9 CONTROL DE CALIDAD")
    hdr(ws, 2, ["Control", "Descripción", "Resultado"])
    ctrl = [
        ("C1 Año base", "Año base entre 2020 y el año final", f"=IF(AND({ent}B5>=2020,{ent}B5<{ent}B7),\"OK\",\"ERROR\")"),
        ("C2 Año final", "Año final entre 2021 y 2025 (índice del repositorio)", f"=IF(AND({ent}B7>=2021,{ent}B7<=2025),\"OK\",\"ERROR\")"),
        ("C3 Salario", "Salario base positivo", f"=IF({ent}B6>0,\"OK\",\"ERROR\")"),
        ("C4 Índice", "Índices de diciembre positivos", f"=IF(MIN('4 BASE DE DATOS'!B2:B7)>0,\"OK\",\"ERROR\")"),
        ("C5 Expediente", "ID de expediente no vacío", f"=IF(LEN({ent}B3)>0,\"OK\",\"ERROR\")"),
    ]
    for i, (a, b, f) in enumerate(ctrl, start=3):
        ws.cell(i, 1, a); ws.cell(i, 2, b); ws.cell(i, 3, f)
    ws.column_dimensions["A"].width = 16
    ws.column_dimensions["B"].width = 56
    ws.column_dimensions["C"].width = 14
    ws.protection.sheet = True

    ws = wb.create_sheet("10 HISTORIAL")
    hdr(ws, 1, ["Versión", "Fecha", "Cambio", "Responsable"])
    ws.append(["1.0", FECHA.isoformat(), "Versión institucional inicial con incrementos calculados desde el índice DANE del repositorio.", "ALIADO – equipo de automatización"])
    for col, ancho in zip("ABCD", [10, 14, 90, 30]):
        ws.column_dimensions[col].width = ancho
    wb.save(ruta)


if __name__ == "__main__":
    carpeta = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(carpeta, exist_ok=True)
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datos", "ipc_dane_2003_2026.csv")
    salida = os.path.join(carpeta, "ALIADO_LAB05_PrestacionesIPC_v1.0.xlsx")
    construir(salida, indice_dic(base))
    print(salida)
