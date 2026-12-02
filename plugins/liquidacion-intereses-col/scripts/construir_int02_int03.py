#!/usr/bin/env python3
"""Construye las plantillas institucionales INT02 (año de 360 días) e INT03 (tasa diaria legal).

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

INT02  método principal: capital × TEA × días / 360. Referencia: método de la plantilla original
       (tasa mensual equivalente (1+TEA)^(1/12) − 1, dividida entre 30 días). PENDIENTE: base de 360.
INT03  método: capital × [(1+TEA)^(1/365) − 1] × días (tasa diaria equivalente). PENDIENTE: base normativa.
Ambas: mora de referencia = 1,5 × TIBC (PENDIENTE de texto oficial del art. 884 C. Co.).

Tasas: 4 BASE DE DATOS, del mismo histórico TIBC validado para la i1 (construir_i1_xlsx.OFICIAL).

Uso: python3 construir_int02_int03.py <carpeta_salida>
"""
import datetime as dt
import os
import sys

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from construir_i1_xlsx import OFICIAL, FUENTE

INSTITUCION = "ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S."
FECHA = dt.date(2026, 12, 2)
FILL_IN = PatternFill("solid", fgColor="FFF2CC")
FILL_AUTO = PatternFill("solid", fgColor="E7E6E6")
FILL_PEND = PatternFill("solid", fgColor="F8CBAD")
FILL_HDR = PatternFill("solid", fgColor="1F3864")
OK_FILL = PatternFill("solid", fgColor="C6EFCE")
ERR_FILL = PatternFill("solid", fgColor="FFC7CE")
FILAS_MOTOR = 120
N_BASE = 200

# Configuración por plantilla
CONFIG = {
    "INT02": {
        "codigo": "ALIADO_INT02_TasaLegal360",
        "titulo": "Intereses corrientes y de mora — tasa mensual legal vigente para año de 360 días (i2)",
        "divisor": 360,
        "divisor_pend": "PENDIENTE: base de 360 días; el texto normativo no se ha leído.",
        "metodo": "Método principal: interés = capital × TEA × días / 360. Referencia de la plantilla original: mensual = (1+TEA)^(1/12) − 1, sobre 30 días.",
        "modo": "anual360",
    },
    "INT03": {
        "codigo": "ALIADO_INT03_TasaDiariaLegal",
        "titulo": "Intereses corrientes y de mora — tasa diaria legal vigente (i3)",
        "divisor": None,
        "divisor_pend": "PENDIENTE: base normativa de la tasa diaria; la plantilla usa (1+TEA)^(1/365) − 1.",
        "metodo": "Método: interés = capital × [(1+TEA)^(1/365) − 1] × días (tasa diaria equivalente).",
        "modo": "diaria",
    },
}


def hdr(ws, fila, cols):
    for j, c in enumerate(cols, start=1):
        cell = ws.cell(fila, j, c)
        cell.fill = FILL_HDR
        cell.font = Font(bold=True, color="FFFFFF")
        cell.alignment = Alignment(wrap_text=True, vertical="center")


def construir(ruta, clave):
    cfg = CONFIG[clave]
    modo = cfg["modo"]
    wb = Workbook()
    wb.remove(wb.active)

    ws = wb.create_sheet("0 PORTADA")
    ws["A1"] = INSTITUCION
    ws["A1"].font = Font(bold=True, size=13, color="1F3864")
    ws["A2"] = cfg["titulo"]
    ws["A2"].font = Font(bold=True, size=12)
    for i, (k, v) in enumerate([
        ("Código institucional", cfg["codigo"]), ("Versión", "1.0"),
        ("Fecha de última actualización", FECHA.isoformat()),
        ("Fecha de última verificación normativa", "PENDIENTE (ver FUENTES OFICIALES)"),
        ("Estado operativo", "PENDIENTE_VERIFICACION"),
        ("Descripción", cfg["metodo"]),
    ], start=4):
        ws.cell(i, 1, k).font = Font(bold=True)
        ws.cell(i, 2, v)
    ws.column_dimensions["A"].width = 40
    ws.column_dimensions["B"].width = 110

    ws = wb.create_sheet("1 MANUAL DE USO")
    ws["A1"] = "Manual de uso"
    ws["A1"].font = Font(bold=True, size=12)
    textos = [
        "1. Escriba expediente, cliente, capital, fecha de inicio y fecha hasta en 2 DATOS DE ENTRADA.",
        "2. Revise 9 CONTROL DE CALIDAD: todas las filas deben decir OK.",
        "3. Lea 6 RESULTADOS y 7 INFORME. Para el PDF, ejecute GenerarInforme (ALIADO_Informe.bas).",
        "Método: " + cfg["metodo"],
        "Advertencia: " + cfg["divisor_pend"] + " La regla de mora (1,5 × TIBC) está PENDIENTE de texto oficial.",
        "No sustituye la verificación del abogado responsable. No reutilice este libro para otro expediente.",
    ]
    for i, t in enumerate(textos, start=3):
        ws.cell(i, 1, t).alignment = Alignment(wrap_text=True)
    ws.column_dimensions["A"].width = 130

    ws = wb.create_sheet("2 DATOS DE ENTRADA")
    ws["A1"] = "Datos de entrada (celdas amarillas)"
    ws["A1"].font = Font(bold=True)
    for i, (k, v, fmt) in enumerate([
        ("ID de expediente", "EXP-EJEMPLO-001", None), ("ID de cliente", "CLI-EJEMPLO-001", None),
        ("Capital (pesos)", 10000000, "#,##0"),
        ("Fecha de inicio del periodo", dt.date(2026, 1, 1), "yyyy-mm-dd"),
        ("Fecha hasta donde se liquida", dt.date(2026, 9, 30), "yyyy-mm-dd"),
    ], start=3):
        ws.cell(i, 1, k)
        c = ws.cell(i, 2, v)
        c.fill = FILL_IN
        if fmt:
            c.number_format = fmt
    dv = DataValidation(type="decimal", operator="greaterThan", formula1="0")
    ws.add_data_validation(dv)
    dv.add("B5")
    ws.column_dimensions["A"].width = 34
    ws.column_dimensions["B"].width = 26

    ws = wb.create_sheet("3 PARÁMETROS NORMATIVOS")
    hdr(ws, 1, ["Parámetro", "Valor", "Fuente", "Estado"])
    p_div = cfg["divisor"] if cfg["divisor"] else 365
    filas = [
        ("Base de días (divisor)" if modo == "anual360" else "Base de días (exponente 1/365)", p_div,
         cfg["divisor_pend"], "PENDIENTE"),
        ("Factor de mora sobre TIBC", 1.5, "Tope de usura: 1,5 × interés bancario corriente (art. 884 C. Co.; no leído)", "PENDIENTE"),
    ]
    for i, f in enumerate(filas, start=2):
        for j, v in enumerate(f, start=1):
            c = ws.cell(i, j, v)
            if j == 4:
                c.fill = FILL_PEND
    for col, ancho in zip("ABCD", [34, 10, 92, 14]):
        ws.column_dimensions[col].width = ancho

    ws = wb.create_sheet("4 BASE DE DATOS")
    hdr(ws, 1, ["Mes", "TIBC % efectiva anual", "Resolución Superfinanciera"])
    for i, ((a, m), (tibc, res)) in enumerate(sorted(OFICIAL.items()), start=2):
        ws.cell(i, 1, dt.date(a, m, 1)).number_format = "yyyy-mm"
        ws.cell(i, 2, tibc)
        ws.cell(i, 3, res)
    ws.cell(N_BASE + 2, 1, FUENTE).font = Font(italic=True)
    for col, ancho in zip("ABC", [14, 22, 28]):
        ws.column_dimensions[col].width = ancho

    ws = wb.create_sheet("5 MOTOR DE CÁLCULO")
    ws["A1"] = "Motor de cálculo — no editar (hoja protegida sin contraseña)"
    ws["A1"].font = Font(bold=True)
    cols = ["Mes", "Días en el periodo", "TIBC %", "Tasa mora %", "Interés corriente", "Interés de mora (referencia)"]
    if modo == "anual360":
        cols.append("Referencia plantilla original (corriente)")
    hdr(ws, 5, cols)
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
        ws.cell(r, 1).number_format = "yyyy-mm"
        ws.cell(r, 2, f"=IF(A{r}=\"\",0,MAX(0,MIN({ent}$B$7,EOMONTH(A{r},0))-MAX({ent}$B$6,A{r})+1))")
        ws.cell(r, 3, f"=IF(A{r}=\"\",\"\",IFERROR(INDEX({bd}$B$2:$B${N_BASE},MATCH(A{r},{bd}$A$2:$A${N_BASE},0)),\"\"))")
        ws.cell(r, 4, f"=IF(C{r}=\"\",\"\",C{r}*{par}$B$3)")
        if modo == "anual360":
            ws.cell(r, 5, f"=IF(OR(B{r}=0,C{r}=\"\"),0,{ent}$B$5*C{r}/100*B{r}/{par}$B$2)")
            ws.cell(r, 6, f"=IF(OR(B{r}=0,D{r}=\"\"),0,{ent}$B$5*D{r}/100*B{r}/{par}$B$2)")
            ws.cell(r, 7, f"=IF(OR(B{r}=0,C{r}=\"\"),0,{ent}$B$5*((1+C{r}/100)^(1/12)-1)/30*B{r})")
        else:
            ws.cell(r, 5, f"=IF(OR(B{r}=0,C{r}=\"\"),0,{ent}$B$5*((1+C{r}/100)^(1/365)-1)*B{r})")
            ws.cell(r, 6, f"=IF(OR(B{r}=0,D{r}=\"\"),0,{ent}$B$5*((1+D{r}/100)^(1/365)-1)*B{r})")
        for j in range(1, len(cols) + 1):
            ws.cell(r, j).fill = FILL_AUTO
    last = 6 + FILAS_MOTOR - 1
    ws.column_dimensions["A"].width = 12
    for j in range(2, len(cols) + 1):
        ws.column_dimensions[chr(64 + j)].width = 24
    ws.protection.sheet = True

    ws = wb.create_sheet("6 RESULTADOS")
    mot = "'5 MOTOR DE CÁLCULO'!"
    ws["A1"] = "Resultados"
    ws["A1"].font = Font(bold=True)
    filas = [
        ("Días liquidados", f"=SUM({mot}B6:B{last})", "0"),
        ("Interés corriente total (pesos)", f"=ROUND(SUM({mot}E6:E{last}),2)", "#,##0.00"),
        ("Interés de mora de referencia (pesos)", f"=ROUND(SUM({mot}F6:F{last}),2)", "#,##0.00"),
    ]
    if modo == "anual360":
        filas.append(("Referencia plantilla original (pesos)", f"=ROUND(SUM({mot}G6:G{last}),2)", "#,##0.00"))
    filas.append(("Estado de controles", "=IF(COUNTIF('9 CONTROL DE CALIDAD'!C3:C8,\"ERROR\")=0,\"OK\",\"REVISAR\")", "@"))
    for i, (k, f, fmt) in enumerate(filas, start=3):
        ws.cell(i, 1, k).font = Font(bold=True)
        c = ws.cell(i, 2, f)
        c.fill = FILL_AUTO
        c.number_format = fmt
    ws.column_dimensions["A"].width = 40
    ws.column_dimensions["B"].width = 22
    ws.protection.sheet = True
    estado_fila = 3 + len(filas) - 1

    ws = wb.create_sheet("7 INFORME")
    ws["A1"] = ("=\"Expediente \"&'2 DATOS DE ENTRADA'!B3&\": capital $\"&TEXT('2 DATOS DE ENTRADA'!B5,\"#,##0\")"
                "&\". Días: \"&'6 RESULTADOS'!B3&\". Interés corriente: $\"&TEXT('6 RESULTADOS'!B4,\"#,##0.00\")"
                "&\". Mora de referencia: $\"&TEXT('6 RESULTADOS'!B5,\"#,##0.00\")&\". Controles: \"&'6 RESULTADOS'!B" + str(estado_fila) + "&\".\"")
    ws["A3"] = "Advertencia: la base de días y la regla de mora están PENDIENTES de verificación en texto oficial."
    ws.column_dimensions["A"].width = 130

    ws = wb.create_sheet("8 FUENTES OFICIALES")
    hdr(ws, 1, ["Fuente", "Uso", "Estado de verificación"])
    for i, f in enumerate([
        ("Superfinanciera, Histórico TIBC (4 BASE DE DATOS)", "Tasa mensual", "Validado en la i1 (2024-01 a 2026-09); contraste directo pendiente"),
        ("Código de Comercio, art. 884", "Factor de mora", "PENDIENTE: texto no leído"),
        ("Base normativa de " + ("360 días" if modo == "anual360" else "la tasa diaria"), "Divisor o exponente del método", "PENDIENTE: fundamento no verificado"),
    ], start=2):
        for j, v in enumerate(f, start=1):
            ws.cell(i, j, v).alignment = Alignment(wrap_text=True, vertical="top")
    for col, ancho in zip("ABC", [70, 30, 60]):
        ws.column_dimensions[col].width = ancho

    ws = wb.create_sheet("9 CONTROL DE CALIDAD")
    hdr(ws, 2, ["Control", "Descripción", "Resultado"])
    ent_ = "'2 DATOS DE ENTRADA'!"
    controles_ = [
        ("C1 Fechas", "Fecha hasta igual o posterior a la fecha de inicio", f"=IF({ent_}B7>={ent_}B6,\"OK\",\"ERROR\")"),
        ("C2 Capital", "Capital mayor que cero", f"=IF({ent_}B5>0,\"OK\",\"ERROR\")"),
        ("C3 Tasas", "Todo mes con días tiene TIBC en la base",
         f"=IF(SUMPRODUCT(({mot}B6:B{last}>0)*({mot}C6:C{last}=\"\"))=0,\"OK\",\"ERROR\")"),
        ("C4 Días", "Días calculados igualan fecha hasta − inicio + 1",
         f"=IF('6 RESULTADOS'!B3={ent_}B7-{ent_}B6+1,\"OK\",\"ERROR\")"),
        ("C5 Base vigente", "Fecha hasta no supera el último mes de la base",
         f"=IF({ent_}B7<=EOMONTH(MAX('4 BASE DE DATOS'!A2:A{N_BASE}),0),\"OK\",\"ERROR\")"),
        ("C6 Expediente", "ID de expediente no vacío", f"=IF(LEN({ent_}B3)>0,\"OK\",\"ERROR\")"),
    ]
    for i, (a, b, f) in enumerate(controles_, start=3):
        ws.cell(i, 1, a)
        ws.cell(i, 2, b)
        ws.cell(i, 3, f)
    ws.conditional_formatting.add("C3:C8", CellIsRule(operator="equal", formula=['"OK"'], fill=OK_FILL))
    ws.conditional_formatting.add("C3:C8", CellIsRule(operator="equal", formula=['"ERROR"'], fill=ERR_FILL))
    ws.column_dimensions["A"].width = 18
    ws.column_dimensions["B"].width = 62
    ws.column_dimensions["C"].width = 14
    ws.protection.sheet = True

    ws = wb.create_sheet("10 HISTORIAL")
    hdr(ws, 1, ["Versión", "Fecha", "Cambio", "Responsable"])
    ws.append(["1.0", FECHA.isoformat(), "Versión institucional inicial; métodos y pendientes documentados.", "ALIADO – equipo de automatización"])
    for col, ancho in zip("ABCD", [10, 14, 90, 30]):
        ws.column_dimensions[col].width = ancho

    wb.save(ruta)


if __name__ == "__main__":
    carpeta = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(carpeta, exist_ok=True)
    for clave in ("INT02", "INT03"):
        salida = os.path.join(carpeta, CONFIG[clave]["codigo"] + "_v1.0.xlsx")
        construir(salida, clave)
        print(salida)
