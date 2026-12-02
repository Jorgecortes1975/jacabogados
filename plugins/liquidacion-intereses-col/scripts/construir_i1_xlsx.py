#!/usr/bin/env python3
"""Reconstruye la plantilla i1 (intereses corrientes y de mora, tasa mensual legal de libre
asignación, año de 365 días) como libro .xlsx con fórmulas, sin macros.

Fuente de tasas: Histórico TIBC de la Superfinanciera (resoluciones indicadas en la hoja TASAS).
Método principal: interés simple = capital × TEA × días / divisor (decisión adoptada).
Método plantilla (comparación): TNA = ((TEA+1)^(1/12) − 1) × 12, tasa mensual = TNA/12, base 30.

Uso: python3 construir_i1_xlsx.py <salida.xlsx>
"""
import sys
import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

# Valores oficiales, Histórico TIBC (consumo y ordinario), efectivo anual en %.
# (año, mes): (IBC %, resolución). Validados contra la plantilla i1 para 2024-01 a 2026-09.
OFICIAL = {
    (2024, 1): (23.32, "2331"), (2024, 2): (23.31, "0150"), (2024, 3): (22.20, "0400"),
    (2024, 4): (22.06, "0598"), (2024, 5): (21.02, "0872"), (2024, 6): (20.56, "1143"),
    (2024, 7): (19.66, "1308"), (2024, 8): (19.47, "1519"), (2024, 9): (19.23, "1688"),
    (2024, 10): (18.78, "1901"), (2024, 11): (18.60, "2168"), (2024, 12): (17.59, "2394"),
    (2025, 1): (16.59, "2620"), (2025, 2): (17.53, "0138"), (2025, 3): (16.61, "0352"),
    (2025, 4): (17.08, "0579"), (2025, 5): (17.31, "0837"), (2025, 6): (17.03, "1078"),
    (2025, 7): (16.52, "1254"), (2025, 8): (16.78, "1490"), (2025, 9): (16.67, "1658"),
    (2025, 10): (16.24, "1821"), (2025, 11): (16.66, "1995"), (2025, 12): (16.68, "2134"),
    (2026, 1): (16.24, "2288"), (2026, 2): (16.82, "0250"), (2026, 3): (17.01, "0405"),
    (2026, 4): (17.84, "0517"), (2026, 5): (18.78, "0662"), (2026, 6): (19.19, "0823"),
    (2026, 7): (19.19, "0965"), (2026, 8): (19.77, "1139"), (2026, 9): (19.49, "1260"),
    (2026, 10): (19.06, "1472"), (2026, 11): (18.89, "1707"), (2026, 12): (19.51, "1908"),
}
# Plantilla original i1: valores de 2024-01 a 2026-09 coinciden con lo anterior; 2026-10 a 12 no están.
FUENTE = ("Superfinanciera, Histórico TIBC (consumo y ordinario). Publicación: "
          "https://www.superfinanciera.gov.co/publicaciones/10829/ (categoría Interés Bancario Corriente)")
N_MESES_CALCULO = 120   # 10 años de filas de cálculo

AZ = "1F3864"
F_IN = PatternFill("solid", fgColor="FFF2CC")
F_HDR = PatternFill("solid", fgColor=AZ)
FONT = "Arial"


def fnt(bold=False, color="000000"):
    return Font(name=FONT, bold=bold, color=color, size=10)


def hdr(ws, fila, textos):
    for i, t in enumerate(textos, start=1):
        c = ws.cell(row=fila, column=i, value=t)
        c.font = fnt(True, "FFFFFF")
        c.fill = F_HDR
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")


def construir(ruta):
    wb = Workbook()
    wb.remove(wb.active)
    leeme = wb.create_sheet("LEEME")
    ent = wb.create_sheet("ENTRADA")
    tas = wb.create_sheet("TASAS")
    cal = wb.create_sheet("CALCULO")
    res = wb.create_sheet("RESUMEN")
    val = wb.create_sheet("VALIDACION")

    # ---------------- LEEME
    lineas = [
        "Plantilla i1 reconstruida: intereses corrientes y de mora, tasa mensual legal de libre asignación, año de 365 días.",
        "Sin macros. Todas las cifras de cálculo son fórmulas. Celdas amarillas: datos de entrada.",
        "Método principal (decisión adoptada): interés simple = capital × TEA × días / divisor.",
        "Método de comparación (plantilla original): TNA = ((TEA+1)^(1/12) − 1) × 12; interés = capital × (TNA/12) / 100 / 30 × días.",
        "Mora: tope de usura = 1,5 × IBC certificado (efectivo anual), según el artículo 884 del Código de Comercio y el artículo 305 del Código Penal. Verificar texto vigente.",
        "Fuente de tasas: " + FUENTE,
        "Tasas cargadas de 2024-01 a 2026-12 desde resoluciones de la Superfinanciera. Para años anteriores, cargar desde el Histórico TIBC completo.",
        "Estado: cálculo verificado contra la plantilla original para 2024-01 a 2026-09. La validación del método de conversión sigue pendiente de decisión del abogado.",
        "Ningún resultado es definitivo sin revisión del abogado responsable.",
    ]
    for i, t in enumerate(lineas, start=1):
        leeme.cell(row=i, column=1, value=t).font = fnt(i == 1)
    leeme.column_dimensions["A"].width = 150

    # ---------------- ENTRADA
    ent["A1"] = "ENTRADA DE DATOS"
    ent["A1"].font = fnt(True, AZ)
    filas = [
        ("Capital (COP)", 10000000, "#,##0.00"),
        ("Fecha inicial del crédito (corriente)", dt.date(2026, 1, 1), "dd/mm/yyyy"),
        ("Fecha final del interés corriente", dt.date(2026, 9, 30), "dd/mm/yyyy"),
        ("Fecha final de la mora (vacía = sin mora)", None, "dd/mm/yyyy"),
        ("Divisor anual", 365, "0"),
    ]
    for i, (et, v, fmt) in enumerate(filas, start=3):
        ent.cell(row=i, column=1, value=et).font = fnt()
        c = ent.cell(row=i, column=2, value=v)
        c.fill = F_IN
        c.font = fnt(False, "0000FF")
        c.number_format = fmt
    dv = DataValidation(type="list", formula1='"360,365"', allow_blank=False)
    ent.add_data_validation(dv)
    dv.add("B7")
    ent["A9"] = "Fecha de inicio de la mora = fecha inicial del crédito. Si la providencia fija otra fecha, cambiar B4 y revisar."
    ent["A9"].font = fnt(False, "595959")
    ent.column_dimensions["A"].width = 52
    ent.column_dimensions["B"].width = 18

    # ---------------- TASAS
    hdr(tas, 1, ["Mes (primer día)", "Año", "Mes", "IBC efectivo anual (%)", "Tope de mora EA (%) = IBC × 1,5",
                 "Resolución Superfinanciera", "Fuente", "Estado"])
    fila = 2
    for (a, m), (v, res_no) in sorted(OFICIAL.items()):
        tas.cell(row=fila, column=1, value=dt.date(a, m, 1)).number_format = "dd/mm/yyyy"
        tas.cell(row=fila, column=2, value=a)
        tas.cell(row=fila, column=3, value=m)
        tas.cell(row=fila, column=4, value=v).number_format = "0.00"
        tas.cell(row=fila, column=5, value=f"=D{fila}*1.5").number_format = "0.00"
        tas.cell(row=fila, column=6, value=f"Resolución {res_no} de {a}")
        tas.cell(row=fila, column=7, value=FUENTE)
        tas.cell(row=fila, column=8, value="OFICIAL (Histórico TIBC)")
        fila += 1
    ult_tas = fila - 1
    tas.column_dimensions["A"].width = 16
    tas.column_dimensions["G"].width = 60
    tas.freeze_panes = "A2"

    # ---------------- CALCULO
    hdr(cal, 1, ["Nº", "Mes", "Días corriente", "TEA corriente (%)", "Interés corriente (método adoptado)",
                 "Días mora", "Tope mora EA (%)", "Interés mora (método adoptado)",
                 "TNA plantilla (%)", "Interés corriente (método plantilla)", "Interés mora (método plantilla)"])
    rng_mes = f"TASAS!$A$2:$A${ult_tas}"
    rng_ibc = f"TASAS!$D$2:$D${ult_tas}"
    rng_tope = f"TASAS!$E$2:$E${ult_tas}"
    for k in range(1, N_MESES_CALCULO + 1):
        r = k + 1
        # Primer día del mes k, a partir del mes de inicio
        cal.cell(row=r, column=1, value=k)
        cal.cell(row=r, column=2, value=f"=DATE(YEAR(ENTRADA!$B$4),MONTH(ENTRADA!$B$4)+A{r}-1,1)").number_format = "mm/yyyy"
        fin_mes = f"EOMONTH(B{r},0)"
        ini_c = f"MAX(ENTRADA!$B$4,B{r})"
        fin_c = f"MIN(ENTRADA!$B$5,{fin_mes})"
        cal.cell(row=r, column=3, value=f'=IF({ini_c}>{fin_c},0,{fin_c}-{ini_c}+1)')
        cal.cell(row=r, column=4, value=f'=IF(C{r}=0,"",IF(ISNA(MATCH(B{r},{rng_mes},0)),"SIN TASA",INDEX({rng_ibc},MATCH(B{r},{rng_mes},0))))')
        cal.cell(row=r, column=5, value=f'=IF(C{r}=0,0,IF(ISNUMBER(D{r}),ENTRADA!$B$3*D{r}/100*C{r}/ENTRADA!$B$7,"SIN TASA"))').number_format = "#,##0.00"
        # Mora
        ini_m = f"MAX(ENTRADA!$B$4,B{r})"
        fin_m = f'IF(ENTRADA!$B$6="",0,MIN(ENTRADA!$B$6,{fin_mes}))'
        cal.cell(row=r, column=6, value=f'=IF(ENTRADA!$B$6="",0,IF({ini_m}>{fin_m},0,{fin_m}-{ini_m}+1))')
        cal.cell(row=r, column=7, value=f'=IF(F{r}=0,"",IF(ISNA(MATCH(B{r},{rng_mes},0)),"SIN TASA",INDEX({rng_tope},MATCH(B{r},{rng_mes},0))))')
        cal.cell(row=r, column=8, value=f'=IF(F{r}=0,0,IF(ISNUMBER(G{r}),ENTRADA!$B$3*G{r}/100*F{r}/ENTRADA!$B$7,"SIN TASA"))').number_format = "#,##0.00"
        # Método plantilla: TNA = ((TEA+1)^(1/12)-1)*12 ; mensual = TNA/12 ; base 30
        cal.cell(row=r, column=9, value=f'=IF(ISNUMBER(D{r}),(((D{r}/100+1)^(1/12))-1)*12*100,"")').number_format = "0.0000"
        cal.cell(row=r, column=10, value=f'=IF(C{r}=0,0,IF(ISNUMBER(I{r}),ENTRADA!$B$3*(I{r}/12)/100/30*C{r},"SIN TASA"))').number_format = "#,##0.00"
        cal.cell(row=r, column=11, value=f'=IF(F{r}=0,0,IF(ISNUMBER(G{r}),ENTRADA!$B$3*(((G{r}/100+1)^(1/12))-1)*12/12/100/30*F{r},"SIN TASA"))').number_format = "#,##0.00"
    cal.freeze_panes = "A2"
    for col, w in zip("ABCDEFGHIJK", [6, 10, 12, 14, 22, 12, 14, 22, 14, 24, 24]):
        cal.column_dimensions[col].width = w
    ult_cal = N_MESES_CALCULO + 1

    # ---------------- RESUMEN
    res["A1"] = "RESUMEN"
    res["A1"].font = fnt(True, AZ)
    rows = [
        ("Días corrientes totales", f"=SUM(CALCULO!C2:C{ult_cal})", "0"),
        ("Días esperados (fin − inicio + 1)", "=ENTRADA!B5-ENTRADA!B4+1", "0"),
        ("Control de días", '=IF(B2=B3,"OK","REVISAR")', None),
        ("Interés corriente, método adoptado (COP)", f'=IF(COUNTIF(CALCULO!E2:E{ult_cal},"SIN TASA")>0,"SIN TASA: revisar TASAS",SUM(CALCULO!E2:E{ult_cal}))', "#,##0.00"),
        ("Interés de mora, método adoptado (COP)", f'=IF(COUNTIF(CALCULO!H2:H{ult_cal},"SIN TASA")>0,"SIN TASA: revisar TASAS",SUM(CALCULO!H2:H{ult_cal}))', "#,##0.00"),
        ("Interés corriente, método plantilla (COP)", f'=IF(COUNTIF(CALCULO!J2:J{ult_cal},"SIN TASA")>0,"SIN TASA",SUM(CALCULO!J2:J{ult_cal}))', "#,##0.00"),
        ("Interés de mora, método plantilla (COP)", f'=IF(COUNTIF(CALCULO!K2:K{ult_cal},"SIN TASA")>0,"SIN TASA",SUM(CALCULO!K2:K{ult_cal}))', "#,##0.00"),
        ("Diferencia corriente: plantilla − adoptado (COP)", '=IF(AND(ISNUMBER(B7),ISNUMBER(B5)),B7-B5,"PENDIENTE")', "#,##0.00"),
        ("Estado", '=IF(B4<>"OK","REVISAR DÍAS",IF(ISNUMBER(B5),"CÁLCULO COMPLETO: pendiente revisión del abogado","PENDIENTE: tasas faltantes"))', None),
    ]
    for i, (et, fx, fmt) in enumerate(rows, start=2):
        res.cell(row=i, column=1, value=et).font = fnt()
        c = res.cell(row=i, column=2, value=fx)
        c.font = fnt(True)
        if fmt:
            c.number_format = fmt
    res.column_dimensions["A"].width = 58
    res.column_dimensions["B"].width = 48

    # ---------------- VALIDACION
    hdr(val, 1, ["Mes", "IBC plantilla i1 original", "IBC oficial (Histórico TIBC)", "Coincide", "Resolución"])
    plantilla_i1 = {}
    for (a, m), (v, rn) in OFICIAL.items():
        if (a, m) <= (2026, 9):
            plantilla_i1[(a, m)] = v
    fila = 2
    for (a, m), (v, rn) in sorted(OFICIAL.items()):
        val.cell(row=fila, column=1, value=dt.date(a, m, 1)).number_format = "mm/yyyy"
        p = plantilla_i1.get((a, m))
        val.cell(row=fila, column=2, value=p if p is not None else "NO CARGADO EN LA PLANTILLA ORIGINAL")
        val.cell(row=fila, column=3, value=v)
        val.cell(row=fila, column=4, value=f'=IF(ISNUMBER(B{fila}),IF(ABS(B{fila}-C{fila})<0.0001,"SÍ","NO"),"FALTA EN ORIGINAL")')
        val.cell(row=fila, column=5, value=f"Resolución {rn} de {a}")
        fila += 1
    val.cell(row=fila + 1, column=1, value="Coincidencias").font = fnt(True)
    val.cell(row=fila + 1, column=2, value=f'=COUNTIF(D2:D{fila - 1},"SÍ")')
    val.cell(row=fila + 2, column=1, value="Diferencias").font = fnt(True)
    val.cell(row=fila + 2, column=2, value=f'=COUNTIF(D2:D{fila - 1},"NO")')
    val.cell(row=fila + 3, column=1, value="Faltantes en plantilla original").font = fnt(True)
    val.cell(row=fila + 3, column=2, value=f'=COUNTIF(D2:D{fila - 1},"FALTA EN ORIGINAL")')
    for col, w in zip("ABCDE", [12, 34, 30, 18, 30]):
        val.column_dimensions[col].width = w

    for ws in wb.worksheets:
        ws.sheet_view.showGridLines = False
    wb.save(ruta)
    return ruta


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    print(construir(sys.argv[1]))
