#!/usr/bin/env python3
"""Construye ALIADO_INT01_TasaLegalLibreAsignacion365_v1.0.xlsx (sin macros).

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

Plantilla i1 institucional: intereses corrientes y de mora sobre capital, con la tasa del
Histórico TIBC (Superfinanciera) por mes, interés simple: capital × TEA × días / divisor.
Mora de referencia: 1,5 × TIBC (tope de usura), PENDIENTE de texto oficial del art. 884 C. Co.

Hojas: 0 PORTADA, 1 MANUAL DE USO, 2 DATOS DE ENTRADA, 3 PARÁMETROS NORMATIVOS, 4 BASE DE DATOS,
5 MOTOR DE CÁLCULO, 6 RESULTADOS, 7 INFORME, 8 FUENTES OFICIALES, 9 CONTROL DE CALIDAD,
10 HISTORIAL. Los nombres de 6, 7 y 9 coinciden con ALIADO_Informe.bas.

Uso: python3 construir_int01_institucional.py <carpeta_salida>
"""
import datetime as dt
import os
import sys

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from construir_i1_xlsx import OFICIAL, FUENTE  # tasas TIBC ya validadas en la i1

INSTITUCION = "ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S."
FECHA = dt.date(2026, 12, 2)
FILL_IN = PatternFill("solid", fgColor="FFF2CC")
FILL_AUTO = PatternFill("solid", fgColor="E7E6E6")
FILL_PEND = PatternFill("solid", fgColor="F8CBAD")
FILL_HDR = PatternFill("solid", fgColor="1F3864")
OK_FILL = PatternFill("solid", fgColor="C6EFCE")
ERR_FILL = PatternFill("solid", fgColor="FFC7CE")
FILAS_MOTOR = 120          # 10 años de meses
N_BASE = 200               # capacidad de la base de tasas


def hdr(ws, fila, cols):
    for j, c in enumerate(cols, start=1):
        cell = ws.cell(fila, j, c)
        cell.fill = FILL_HDR
        cell.font = Font(bold=True, color="FFFFFF")
        cell.alignment = Alignment(wrap_text=True, vertical="center")


def portada(wb):
    ws = wb.create_sheet("0 PORTADA")
    ws["A1"] = INSTITUCION
    ws["A1"].font = Font(bold=True, size=13, color="1F3864")
    ws["A2"] = "Intereses corrientes y de mora — tasa mensual legal de libre asignación, año de 365 días (i1)"
    ws["A2"].font = Font(bold=True, size=12)
    filas = [
        ("Código institucional", "ALIADO_INT01_TasaLegalLibreAsignacion365"),
        ("Versión", "1.0"),
        ("Fecha de última actualización", FECHA.isoformat()),
        ("Fecha de última verificación normativa", "Tasas TIBC: resoluciones indicadas en 4 BASE DE DATOS (contraste pendiente). Mora: PENDIENTE"),
        ("Estado operativo", "PENDIENTE_ACTUALIZACION"),
        ("Descripción", "Liquida intereses corrientes y de mora sobre un capital en un periodo, con la TIBC mensual de la Superfinanciera y el método adoptado (interés simple, año de 365 días)."),
    ]
    for i, (k, v) in enumerate(filas, start=4):
        ws.cell(i, 1, k).font = Font(bold=True)
        ws.cell(i, 2, v)
    ws.column_dimensions["A"].width = 40
    ws.column_dimensions["B"].width = 100


def manual(wb):
    ws = wb.create_sheet("1 MANUAL DE USO")
    lineas = [
        ("Finalidad", "Liquidar intereses corrientes y de mora sobre capital, por mes, con la TIBC vigente de cada mes."),
        ("Pasos", "1. Escriba expediente, cliente, capital, fecha de inicio y fecha hasta donde se liquida (celdas amarillas de 2 DATOS DE ENTRADA).",
         "2. Revise 9 CONTROL DE CALIDAD: todas las filas deben decir OK.",
         "3. Lea 6 RESULTADOS y 7 INFORME. Para el informe en PDF, ejecute la macro GenerarInforme (ver ALIADO_Informe.bas)."),
        ("Metodología", "Interés corriente del mes = capital × TIBC % / 100 × días del mes en el periodo / 365. Mora de referencia = capital × 1,5 × TIBC % / 100 × días / 365."),
        ("Advertencias", "El factor 1,5 (tope de usura) y la regla de mora son PENDIENTES de texto oficial. La convención de 365 días es una decisión de método, no una norma.",
         "La tasa de cada mes debe corresponder a la TIBC certificada por la Superfinanciera. Si falta un mes en 4 BASE DE DATOS, el control C3 marca ERROR.",
         "No sustituye la verificación del abogado responsable. No reutilice este libro para otro expediente sin copiarlo de nuevo."),
        ("Respaldo", "Guarde una copia del libro con la fecha del cálculo. Recuperación desde la carpeta 07 de Drive."),
    ]
    ws["A1"] = "Manual de uso"
    ws["A1"].font = Font(bold=True, size=12)
    r = 3
    for item in lineas:
        ws.cell(r, 1, item[0]).font = Font(bold=True)
        for linea in item[1:]:
            r += 1
            ws.cell(r, 1, linea).alignment = Alignment(wrap_text=True)
        r += 2
    ws.column_dimensions["A"].width = 130


def entrada(wb):
    ws = wb.create_sheet("2 DATOS DE ENTRADA")
    ws["A1"] = "Datos de entrada (celdas amarillas)"
    ws["A1"].font = Font(bold=True)
    campos = [
        ("ID de expediente", "EXP-EJEMPLO-001", None),
        ("ID de cliente", "CLI-EJEMPLO-001", None),
        ("Capital (pesos)", 10000000, "#,##0"),
        ("Fecha de inicio del periodo", dt.date(2026, 1, 1), "yyyy-mm-dd"),
        ("Fecha hasta donde se liquida", dt.date(2026, 9, 30), "yyyy-mm-dd"),
    ]
    for i, (k, v, fmt) in enumerate(campos, start=3):
        ws.cell(i, 1, k)
        c = ws.cell(i, 2, v)
        c.fill = FILL_IN
        if fmt:
            c.number_format = fmt
    dv = DataValidation(type="decimal", operator="greaterThan", formula1="0")
    dv.error = "El capital debe ser mayor que cero"
    ws.add_data_validation(dv)
    dv.add("B5")
    ws.column_dimensions["A"].width = 34
    ws.column_dimensions["B"].width = 26


def parametros(wb):
    ws = wb.create_sheet("3 PARÁMETROS NORMATIVOS")
    hdr(ws, 1, ["Parámetro", "Valor", "Fuente", "Estado"])
    filas = [
        ("Divisor de días (año)", 365, "Decisión de método adoptada (interés simple, TEA × días / 365). No es norma.", "DECISIÓN DE MÉTODO"),
        ("Factor de mora sobre TIBC", 1.5, "Tope de usura: 1,5 × interés bancario corriente (art. 884 Código de Comercio; texto no leído)", "PENDIENTE"),
    ]
    for i, f in enumerate(filas, start=2):
        for j, v in enumerate(f, start=1):
            c = ws.cell(i, j, v)
            if j == 4 and v == "PENDIENTE":
                c.fill = FILL_PEND
    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 10
    ws.column_dimensions["C"].width = 90
    ws.column_dimensions["D"].width = 22


def base(wb):
    ws = wb.create_sheet("4 BASE DE DATOS")
    hdr(ws, 1, ["Mes", "TIBC % efectiva anual", "Resolución Superfinanciera"])
    for i, ((a, m), (tibc, res)) in enumerate(sorted(OFICIAL.items()), start=2):
        ws.cell(i, 1, dt.date(a, m, 1)).number_format = "yyyy-mm"
        ws.cell(i, 2, tibc)
        ws.cell(i, 3, res)
    ws.cell(N_BASE + 2, 1, FUENTE).font = Font(italic=True)
    ws.column_dimensions["A"].width = 14
    ws.column_dimensions["B"].width = 22
    ws.column_dimensions["C"].width = 28


def motor(wb):
    ws = wb.create_sheet("5 MOTOR DE CÁLCULO")
    hdr(ws, 5, ["Mes", "Días en el periodo", "TIBC %", "Interés corriente", "Tasa mora %", "Interés de mora (referencia)"])
    ws["A1"] = "Motor de cálculo — no editar (hoja protegida sin contraseña)"
    ws["A1"].font = Font(bold=True)
    ent = "'2 DATOS DE ENTRADA'!"
    par = "'3 PARÁMETROS NORMATIVOS'!"
    bd = "'4 BASE DE DATOS'!"
    fin_mes = f"DATE(YEAR({ent}$B$7),MONTH({ent}$B$7),1)"
    for k in range(FILAS_MOTOR):
        r = 6 + k
        if k == 0:
            ws.cell(r, 1, f"=DATE(YEAR({ent}$B$6),MONTH({ent}$B$6),1)")
        else:
            ws.cell(r, 1, f"=IF(A{r-1}=\"\",\"\",IF(EDATE(A{r-1},1)>{fin_mes},\"\",EDATE(A{r-1},1)))")
        ws.cell(r, 2, f"=IF(A{r}=\"\",0,MAX(0,MIN({ent}$B$7,EOMONTH(A{r},0))-MAX({ent}$B$6,A{r})+1))")
        ws.cell(r, 3, f"=IF(A{r}=\"\",\"\",IFERROR(INDEX({bd}$B$2:$B${N_BASE},MATCH(A{r},{bd}$A$2:$A${N_BASE},0)),\"\"))")
        ws.cell(r, 4, f"=IF(OR(B{r}=0,C{r}=\"\"),0,{ent}$B$5*C{r}/100*B{r}/{par}$B$2)")
        ws.cell(r, 5, f"=IF(C{r}=\"\",\"\",C{r}*{par}$B$3)")
        ws.cell(r, 6, f"=IF(OR(B{r}=0,E{r}=\"\"),0,{ent}$B$5*E{r}/100*B{r}/{par}$B$2)")
        for j in range(1, 7):
            ws.cell(r, j).fill = FILL_AUTO
        ws.cell(r, 1).number_format = "yyyy-mm"
    last = 6 + FILAS_MOTOR - 1
    ws.column_dimensions["A"].width = 12
    for col in "BCDEF":
        ws.column_dimensions[col].width = 22
    ws.protection.sheet = True
    return last


def resultados(wb, last):
    ws = wb.create_sheet("6 RESULTADOS")
    mot = "'5 MOTOR DE CÁLCULO'!"
    ws["A1"] = "Resultados"
    ws["A1"].font = Font(bold=True)
    filas = [
        ("Días liquidados", f"=SUM({mot}B6:B{last})", "0"),
        ("Interés corriente total (pesos)", f"=ROUND(SUM({mot}D6:D{last}),2)", "#,##0.00"),
        ("Interés de mora de referencia (pesos)", f"=ROUND(SUM({mot}F6:F{last}),2)", "#,##0.00"),
        ("Estado de controles", "=IF(COUNTIF('9 CONTROL DE CALIDAD'!C3:C8,\"ERROR\")=0,\"OK\",\"REVISAR\")", "@"),
    ]
    for i, (k, f, fmt) in enumerate(filas, start=3):
        ws.cell(i, 1, k).font = Font(bold=True)
        c = ws.cell(i, 2, f)
        c.fill = FILL_AUTO
        c.number_format = fmt
    ws.column_dimensions["A"].width = 40
    ws.column_dimensions["B"].width = 22
    ws.protection.sheet = True


def informe(wb):
    ws = wb.create_sheet("7 INFORME")
    ws["A1"] = ("=\"Expediente \"&'2 DATOS DE ENTRADA'!B3&\": capital $\"&TEXT('2 DATOS DE ENTRADA'!B5,\"#,##0\")"
                "&\" entre \"&TEXT('2 DATOS DE ENTRADA'!B6,\"yyyy-mm-dd\")&\" y \"&TEXT('2 DATOS DE ENTRADA'!B7,\"yyyy-mm-dd\")"
                "&\". Días: \"&'6 RESULTADOS'!B3&\". Interés corriente: $\"&TEXT('6 RESULTADOS'!B4,\"#,##0.00\")"
                "&\". Mora de referencia: $\"&TEXT('6 RESULTADOS'!B5,\"#,##0.00\")&\". Controles: \"&'6 RESULTADOS'!B6&\".\"")
    ws["A3"] = "Advertencia: la regla de mora (1,5 × TIBC) está PENDIENTE de texto oficial."
    ws.column_dimensions["A"].width = 130


def fuentes(wb):
    ws = wb.create_sheet("8 FUENTES OFICIALES")
    hdr(ws, 1, ["Fuente", "Uso", "Estado de verificación"])
    filas = [
        ("Superfinanciera, Histórico TIBC (resoluciones en 4 BASE DE DATOS)", "Tasa mensual por mes", "Valores de la plantilla i1 validados 2024-01 a 2026-09; contraste directo pendiente"),
        ("Código de Comercio, art. 884 (tope de 1,5 veces el interés bancario corriente)", "Factor de mora", "PENDIENTE: texto no leído"),
        ("Código Civil, art. 1617 regla 3 y art. 2232 (interés judicial)", "Referencia de capitalización", "PENDIENTE: texto no leído"),
    ]
    for i, f in enumerate(filas, start=2):
        for j, v in enumerate(f, start=1):
            ws.cell(i, j, v).alignment = Alignment(wrap_text=True, vertical="top")
    for col, ancho in zip("ABC", [70, 30, 60]):
        ws.column_dimensions[col].width = ancho


def controles(wb, last):
    ws = wb.create_sheet("9 CONTROL DE CALIDAD")
    hdr(ws, 2, ["Control", "Descripción", "Resultado"])
    ent = "'2 DATOS DE ENTRADA'!"
    mot = "'5 MOTOR DE CÁLCULO'!"
    filas = [
        ("C1 Fechas", "Fecha hasta igual o posterior a la fecha de inicio",
         f"=IF({ent}B7>={ent}B6,\"OK\",\"ERROR\")"),
        ("C2 Capital", "Capital mayor que cero", f"=IF({ent}B5>0,\"OK\",\"ERROR\")"),
        ("C3 Tasas", "Todo mes con días en el periodo tiene TIBC en la base",
         f"=IF(SUMPRODUCT(({mot}B6:B{last}>0)*({mot}C6:C{last}=\"\"))=0,\"OK\",\"ERROR\")"),
        ("C4 Días", "Días calculados igualan a fecha hasta − fecha de inicio + 1",
         f"=IF('6 RESULTADOS'!B3={ent}B7-{ent}B6+1,\"OK\",\"ERROR\")"),
        ("C5 Base vigente", "Fecha hasta no supera el último mes de la base de tasas",
         f"=IF({ent}B7<=EOMONTH(MAX('4 BASE DE DATOS'!A2:A{N_BASE}),0),\"OK\",\"ERROR\")"),
        ("C6 Expediente", "ID de expediente no vacío", f"=IF(LEN({ent}B3)>0,\"OK\",\"ERROR\")"),
    ]
    for i, (a, b, f) in enumerate(filas, start=3):
        ws.cell(i, 1, a)
        ws.cell(i, 2, b)
        ws.cell(i, 3, f)
    rango = "C3:C8"
    ws.conditional_formatting.add(rango, CellIsRule(operator="equal", formula=['"OK"'], fill=OK_FILL))
    ws.conditional_formatting.add(rango, CellIsRule(operator="equal", formula=['"ERROR"'], fill=ERR_FILL))
    ws.column_dimensions["A"].width = 18
    ws.column_dimensions["B"].width = 62
    ws.column_dimensions["C"].width = 14
    ws.protection.sheet = True


def historial(wb):
    ws = wb.create_sheet("10 HISTORIAL")
    hdr(ws, 1, ["Versión", "Fecha", "Cambio", "Responsable"])
    ws.append(["1.0", FECHA.isoformat(),
               "Versión institucional con hojas 0 a 10, controles y macro de informe compatible; tasas de la i1.",
               "ALIADO – equipo de automatización"])
    for col, ancho in zip("ABCD", [10, 14, 90, 30]):
        ws.column_dimensions[col].width = ancho


def construir(ruta):
    wb = Workbook()
    wb.remove(wb.active)
    portada(wb)
    manual(wb)
    entrada(wb)
    parametros(wb)
    base(wb)
    last = motor(wb)
    resultados(wb, last)
    informe(wb)
    fuentes(wb)
    controles(wb, last)
    historial(wb)
    wb.save(ruta)


if __name__ == "__main__":
    carpeta = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(carpeta, exist_ok=True)
    salida = os.path.join(carpeta, "ALIADO_INT01_TasaLegalLibreAsignacion365_v1.0.xlsx")
    construir(salida)
    print(salida)
