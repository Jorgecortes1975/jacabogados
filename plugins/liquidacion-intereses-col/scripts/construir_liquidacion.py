#!/usr/bin/env python3
"""Genera Liquidacion_Judicial_Intereses_Colombia.xlsx con fórmulas vivas.

Uso:
  python3 construir_liquidacion.py <salida.xlsx>              # plantilla vacía (entregable)
  python3 construir_liquidacion.py <salida.xlsx> --prueba     # con datos sintéticos de prueba

Los datos sintéticos de prueba NO son datos reales del proceso: sirven solo para comprobar
que las fórmulas responden. La plantilla entregable no contiene cifras, tasas ni fechas.
"""
import sys
import datetime as dt

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.comments import Comment

FN = "Arial"
AZ = "1F3864"
FILL_IN = PatternFill("solid", fgColor="FFF2CC")
FILL_CALC = PatternFill("solid", fgColor="F2F2F2")
FILL_HDR = PatternFill("solid", fgColor=AZ)
FILL_TOT = PatternFill("solid", fgColor="D9E1F2")
FILL_OK = PatternFill("solid", fgColor="C6EFCE")
FILL_WARN = PatternFill("solid", fgColor="FFEB9C")
FILL_BAD = PatternFill("solid", fgColor="FFC7CE")
THIN = Side(style="thin", color="BFBFBF")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
COP = '"$"#,##0.00;("$"#,##0.00);"-"'
DATE_F = "dd/mm/yyyy"
PCT2 = "0.00%"
PCT4 = "0.0000%"
DIAS = "0"
BLUE = "0000FF"

TAS_R0, TAS_R1 = 6, 45      # filas de TASAS
TRA_R0, TRA_R1 = 6, 65      # filas de TRAMOS (60 tramos)
PAG_R0, PAG_R1 = 6, 55      # filas de PAGOS (50 abonos)
AUX_R0, AUX_R1 = 2, 133     # puntos de corte candidatos

PR = {"rad": 4, "desp": 5, "acr": 6, "deu": 7, "nat": 8, "tipo": 9, "origen": 10, "exig": 11,
      "mora": 12, "s0": 13, "sent": 14, "ejec": 15, "solic": 16, "corte": 17, "capital": 18,
      "divisor": 19, "ini_inc": 20, "fin_inc": 21, "factor": 22, "puntos": 23, "redondeo": 24,
      "susp_ini": 25, "susp_fin": 26, "costas": 27, "anterior": 28, "indexa": 29}


def P(k):
    return f"PARAMETROS!$C${PR[k]}"


def TAS(col):
    return f"TASAS!${col}${TAS_R0}:${col}${TAS_R1}"


def TRA(col):
    return f"TRAMOS!${col}${TRA_R0}:${col}${TRA_R1}"


def font(bold=False, color="000000", size=10, italic=False):
    return Font(name=FN, bold=bold, color=color, size=size, italic=italic)


def titulo(ws, texto, sub=None):
    ws["A1"] = texto
    ws["A1"].font = font(True, AZ, 14)
    if sub:
        ws["A2"] = sub
        ws["A2"].font = font(False, "595959", 9, italic=True)


def encabezado(ws, fila, textos, col0=1):
    for i, t in enumerate(textos):
        c = ws.cell(row=fila, column=col0 + i, value=t)
        c.font = font(True, "FFFFFF")
        c.fill = FILL_HDR
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        c.border = BOX


def celda(ws, ref, valor, fmt=None, entrada=False, bold=False, fill=None, wrap=False):
    c = ws[ref]
    c.value = valor
    c.font = font(bold, BLUE if entrada else "000000")
    c.border = BOX
    if entrada:
        c.fill = FILL_IN
    elif fill is not None:
        c.fill = fill
    else:
        c.fill = FILL_CALC
    if fmt:
        c.number_format = fmt
    c.alignment = Alignment(wrap_text=wrap, vertical="center")
    return c


def anchos(ws, mapa):
    for col, w in mapa.items():
        ws.column_dimensions[col].width = w


def build(ruta, prueba=False):
    wb = Workbook()
    wb.remove(wb.active)
    ws_guia = wb.create_sheet("GUIA")
    ws_res = wb.create_sheet("RESUMEN")
    ws_par = wb.create_sheet("PARAMETROS")
    ws_tas = wb.create_sheet("TASAS")
    ws_tra = wb.create_sheet("TRAMOS")
    ws_pag = wb.create_sheet("PAGOS")
    ws_ind = wb.create_sheet("INDEXACION")
    ws_fun = wb.create_sheet("FUNDAMENTOS")
    ws_aud = wb.create_sheet("AUDITORIA")
    ws_aux = wb.create_sheet("AUX_PUNTOS")

    _parametros(ws_par)
    _tasas(ws_tas)
    _pagos(ws_pag)
    _tramos(ws_tra)
    _aux(ws_aux)
    _indexacion(ws_ind)
    _resumen(ws_res)
    _auditoria(ws_aud)
    _fundamentos(ws_fun)
    _guia(ws_guia)

    if prueba:
        _datos_prueba(wb)

    for ws in wb.worksheets:
        ws.sheet_view.showGridLines = False
        ws.page_setup.orientation = "landscape"
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.oddFooter.center.text = "Página &P de &N"
        ws.oddFooter.left.text = "Liquidación de créditos e intereses: borrador sujeto a revisión del abogado"
    wb.active = wb.worksheets.index(ws_res)
    wb.save(ruta)
    return ruta


# ----------------------------------------------------------------- PARAMETROS
def _parametros(ws):
    titulo(ws, "PARÁMETROS Y DATOS DE ENTRADA",
           "Celdas amarillas: datos a diligenciar. Las celdas grises no se editan. Sin datos, los resultados aparecen como PENDIENTE.")
    encabezado(ws, 3, ["Campo", "Valor", "Fuente, criterio o nota"], col0=2)
    filas = [
        ("rad", "Radicado judicial", None, "Número de radicado del proceso (texto)."),
        ("desp", "Despacho judicial", None, "Juzgado o tribunal que profirió la providencia."),
        ("acr", "Acreedor o demandante", None, "Nombre tal como figura en el título o la providencia."),
        ("deu", "Deudor o demandado", None, "Nombre tal como figura en el título o la providencia."),
        ("nat", "Naturaleza de la obligación", None, "Lista: CIVIL, COMERCIAL, LABORAL, PENSIONAL, ADMINISTRATIVA, TRIBUTARIA, OTRA. Determina el régimen (ver FUNDAMENTOS)."),
        ("tipo", "Tipo de interés a liquidar", None, "Lista: LEGAL, REMUNERATORIO, MORATORIO, CONVENCIONAL, OTRO. Una hoja liquida un solo tipo."),
        ("origen", "Fecha de origen de la obligación", DATE_F, "Dato de referencia. No altera el cálculo por sí mismo."),
        ("exig", "Fecha de exigibilidad", DATE_F, "Dato de referencia. Verificar en el título o en la demanda."),
        ("mora", "Fecha de constitución en mora", DATE_F, "Art. 1608 C.C. (verificar texto). Dato de referencia en esta versión."),
        ("s0", "Fecha inicial de causación de intereses (REQUERIDA)", DATE_F, "Primer día que se liquida. Debe justificarse con la providencia o el título."),
        ("sent", "Fecha de sentencia o providencia", DATE_F, "Dato de referencia. No presume aumento de la tasa por el solo hecho de la sentencia."),
        ("ejec", "Fecha de ejecutoria", DATE_F, "Dato de referencia."),
        ("solic", "Fecha de solicitud de pago", DATE_F, "Cuando corresponda. Dato de referencia."),
        ("corte", "Fecha de corte de la liquidación (REQUERIDA)", DATE_F, "Último día incluido, sujeto a la opción de día final (C21)."),
        ("capital", "Capital inicial en COP (REQUERIDO)", COP, "Valor del capital según título o providencia."),
        ("divisor", "Divisor anual (REQUERIDO)", None, "Lista: 360, 365, 366 o AÑO CALENDARIO (365 o 366 según el año de cada tramo). La elección debe justificarse (FUNDAMENTOS)."),
        ("ini_inc", "Incluir día inicial (Sí/No)", None, "Vacío = se incluye. Criterio a confirmar en la providencia."),
        ("fin_inc", "Incluir día final (Sí/No)", None, "Vacío = se incluye. Criterio a confirmar en la providencia."),
        ("factor", "Factor multiplicador global de la tasa", "0.0000", "Vacío = 1. Aplica a todas las tasas base. Solo con fundamento jurídico."),
        ("puntos", "Puntos porcentuales adicionales (anual)", PCT2, "Vacío = 0. Solo cuando exista fundamento jurídico expreso."),
        ("redondeo", "Criterio de redondeo del interés por tramo", None, "Lista: 2 decimales o Entero. Vacío = 2 decimales."),
        ("susp_ini", "Inicio de suspensión de intereses (opcional)", DATE_F, "Único periodo de suspensión soportado en esta versión."),
        ("susp_fin", "Fin de suspensión de intereses (opcional)", DATE_F, "Último día de la suspensión, inclusive."),
        ("costas", "Costas y agencias en derecho aprobadas (COP, opcional)", COP, "Solo si la providencia de aprobación consta en el expediente."),
        ("anterior", "Liquidación anterior en firme (valor o referencia, opcional)", None, "Punto de partida documentado. Si existe, verificar que el capital de partida coincida."),
        ("indexa", "Procede indexación monetaria (Sí/No)", None, "Vacío = No. Ver INDEXACION y el control de compatibilidad con moratorios."),
    ]
    for k, etiqueta, fmt, nota in filas:
        r = PR[k]
        celda(ws, f"B{r}", etiqueta, bold=False, wrap=True)
        celda(ws, f"C{r}", None, fmt=fmt, entrada=True)
        celda(ws, f"D{r}", nota, wrap=True)
        ws.row_dimensions[r].height = 30

    dv_nat = DataValidation(type="list", formula1='"CIVIL,COMERCIAL,LABORAL,PENSIONAL,ADMINISTRATIVA,TRIBUTARIA,OTRA"', allow_blank=True)
    dv_tipo = DataValidation(type="list", formula1='"LEGAL,REMUNERATORIO,MORATORIO,CONVENCIONAL,OTRO"', allow_blank=True)
    dv_div = DataValidation(type="list", formula1='"360,365,366,AÑO CALENDARIO"', allow_blank=True)
    dv_si = DataValidation(type="list", formula1='"Sí,No"', allow_blank=True)
    dv_red = DataValidation(type="list", formula1='"2 decimales,Entero"', allow_blank=True)
    for dv, ref_k in [(dv_nat, "nat"), (dv_tipo, "tipo"), (dv_div, "divisor"),
                      (dv_si, "ini_inc"), (dv_si, "fin_inc"), (dv_si, "indexa"), (dv_red, "redondeo")]:
        ws.add_data_validation(dv)
        dv.add(f"C{PR[ref_k]}")
    dv_fecha = DataValidation(type="date", operator="greaterThan", formula1="36526", allow_blank=True,
                              error="Ingrese una fecha válida (DD/MM/AAAA).", errorTitle="Fecha no válida")
    ws.add_data_validation(dv_fecha)
    for k in ["origen", "exig", "mora", "s0", "sent", "ejec", "solic", "corte", "susp_ini", "susp_fin"]:
        dv_fecha.add(f"C{PR[k]}")
    dv_cap = DataValidation(type="decimal", operator="greaterThanOrEqual", formula1="0", allow_blank=True,
                            error="El capital no puede ser negativo.")
    ws.add_data_validation(dv_cap)
    dv_cap.add(f"C{PR['capital']}")

    anchos(ws, {"A": 2, "B": 46, "C": 26, "D": 80})
    ws.freeze_panes = "C4"


# ----------------------------------------------------------------- TASAS
def _tasas(ws):
    titulo(ws, "TASAS HISTÓRICAS Y FUENTES NORMATIVAS",
           "Una fila por periodo de vigencia. Ordenar por fecha inicial ascendente. No se admiten solapamientos.")
    ws["B3"] = "Constante: tope de referencia (veces el IBC)"
    ws["B3"].font = font(True)
    celda(ws, "C3", 1.5, fmt="0.00", entrada=True)
    ws["D3"] = "Fuente secundaria (concepto SFC y referencia del art. 884 C.Co., tras Ley 510 de 1999): verificar en norma y en SFC."
    ws["D3"].font = font(False, "595959", 9, italic=True)
    ws["B4"] = "Constante: interés judicial civil 6 % EA (art. 2232 C.C., según manual)"
    ws["B4"].font = font(True)
    celda(ws, "C4", 0.06, fmt=PCT2, entrada=True)
    ws["D4"] = "Referencia citada en el manual de liquidación; texto oficial pendiente de confirmación. No se aplica automáticamente."
    ws["D4"].font = font(False, "595959", 9, italic=True)

    cab = ["Nº registro", "Fecha inicial de vigencia", "Fecha final de vigencia", "Naturaleza del interés",
           "Modalidad de crédito", "Interés bancario corriente certificado (IBC)", "Factor multiplicador aplicable",
           "Tasa máxima legal de referencia (IBC × constante C3)", "Tasa efectiva anual informada o pactada (manual)",
           "Tasa base aplicable (antes de factor global y puntos)", "Número de resolución o certificación",
           "Norma y artículo aplicable", "Entidad certificadora", "Enlace oficial de consulta",
           "Fecha de verificación", "Estado de verificación", "Observaciones",
           "Auxiliar: tasa numérica", "Auxiliar: pendiente (1 = sí)"]
    encabezado(ws, 5, cab)
    ws.row_dimensions[5].height = 58
    for r in range(TAS_R0, TAS_R1 + 1):
        celda(ws, f"A{r}", f'=IF(B{r}="","",ROW()-5)', fmt=DIAS)
        celda(ws, f"B{r}", None, fmt=DATE_F, entrada=True)
        celda(ws, f"C{r}", None, fmt=DATE_F, entrada=True)
        celda(ws, f"D{r}", None, entrada=True)
        celda(ws, f"E{r}", None, entrada=True)
        celda(ws, f"F{r}", None, fmt=PCT4, entrada=True)
        celda(ws, f"G{r}", None, fmt="0.00", entrada=True)
        celda(ws, f"H{r}", f'=IF(ISNUMBER(F{r}),F{r}*$C$3,"")', fmt=PCT4)
        celda(ws, f"I{r}", None, fmt=PCT4, entrada=True)
        celda(ws, f"J{r}", f'=IF(B{r}="","",IF(ISNUMBER(I{r}),I{r},IF(ISNUMBER(F{r}),F{r}*IF(ISNUMBER(G{r}),G{r},1),"PENDIENTE")))', fmt=PCT4)
        for col in "KLMNOQ":
            celda(ws, f"{col}{r}", None, entrada=True, fmt=DATE_F if col == "O" else None)
        celda(ws, f"P{r}", f'=IF(B{r}="","",IF(ISNUMBER(J{r}),IF(AND(K{r}<>"",N{r}<>"",O{r}<>""),"DATOS DE VERIFICACIÓN COMPLETOS: CONFIRMAR","PENDIENTE DE VERIFICACIÓN"),"TASA PENDIENTE"))', wrap=True)
        celda(ws, f"R{r}", f'=IF(B{r}="","",IF(ISNUMBER(J{r}),J{r},0))', fmt=PCT4)
        celda(ws, f"S{r}", f'=IF(B{r}="","",IF(ISNUMBER(J{r}),0,1))', fmt=DIAS)
    dv_nat = DataValidation(type="list", formula1='"Remuneratorio,Moratorio,Legal,Convencional,Otro"', allow_blank=True)
    ws.add_data_validation(dv_nat)
    dv_nat.add(f"D{TAS_R0}:D{TAS_R1}")
    ws.conditional_formatting.add(f"P{TAS_R0}:P{TAS_R1}", FormulaRule(formula=[f'LEFT(P{TAS_R0},6)="TASA P"'], fill=FILL_BAD))
    ws.conditional_formatting.add(f"P{TAS_R0}:P{TAS_R1}", FormulaRule(formula=[f'LEFT(P{TAS_R0},9)="PENDIENTE"'], fill=FILL_WARN))
    ws.conditional_formatting.add(f"P{TAS_R0}:P{TAS_R1}", FormulaRule(formula=[f'LEFT(P{TAS_R0},9)="DATOS DE"'], fill=FILL_OK))
    ws.freeze_panes = "C6"
    ws.auto_filter.ref = f"A5:S{TAS_R1}"
    anchos(ws, {"A": 9, "B": 14, "C": 14, "D": 16, "E": 18, "F": 18, "G": 13, "H": 18, "I": 18, "J": 18,
                "K": 22, "L": 26, "M": 24, "N": 30, "O": 14, "P": 30, "Q": 30, "R": 14, "S": 14})


# ----------------------------------------------------------------- PAGOS
def _pagos(ws):
    titulo(ws, "PAGOS, ABONOS E IMPUTACIONES",
           "Un registro por fecha. Imputación según el orden del art. 1653 C.C. (verificar texto): primero intereses, luego capital.")
    cab = ["Nº", "Fecha del pago", "Valor pagado (COP)", "Documento soporte", "Auxiliar: tramo (nº)",
           "Capital insoluto antes del pago", "Intereses pendientes antes del pago", "Valor imputado a intereses",
           "Valor imputado a capital", "Capital insoluto después del pago", "Saldo total después del pago",
           "Fundamento jurídico de la imputación"]
    encabezado(ws, 5, cab)
    ws.row_dimensions[5].height = 45
    for r in range(PAG_R0, PAG_R1 + 1):
        celda(ws, f"A{r}", f'=IF(B{r}="","",ROW()-5)', fmt=DIAS)
        celda(ws, f"B{r}", None, fmt=DATE_F, entrada=True)
        celda(ws, f"C{r}", None, fmt=COP, entrada=True)
        celda(ws, f"D{r}", None, entrada=True)
        celda(ws, f"E{r}", f'=IF(B{r}="","",IF(COUNTIF({TRA("B")},"="&B{r})=0,0,MATCH(B{r},{TRA("B")},0)))', fmt=DIAS)
        celda(ws, f"F{r}", f'=IF(B{r}="","",IF(E{r}=0,"FUERA DE RANGO",INDEX({TRA("F")},E{r})))', fmt=COP)
        celda(ws, f"G{r}", f'=IF(B{r}="","",IF(E{r}=0,"REVISAR",IF(E{r}=1,0,INDEX({TRA("R")},E{r}-1))))', fmt=COP)
        celda(ws, f"H{r}", f'=IF(B{r}="","",IF(E{r}=0,"REVISAR",INDEX({TRA("H")},E{r})))', fmt=COP)
        celda(ws, f"I{r}", f'=IF(B{r}="","",IF(E{r}=0,"REVISAR",INDEX({TRA("I")},E{r})))', fmt=COP)
        celda(ws, f"J{r}", f'=IF(B{r}="","",IF(E{r}=0,"REVISAR",INDEX({TRA("J")},E{r})))', fmt=COP)
        celda(ws, f"K{r}", f'=IF(B{r}="","",IF(AND(ISNUMBER(J{r}),ISNUMBER(G{r}),ISNUMBER(H{r})),J{r}+G{r}-H{r},"REVISAR"))', fmt=COP)
        celda(ws, f"L{r}", f'=IF(B{r}="","","Art. 1653 C.C. (confirmar texto oficial): primero intereses, luego capital")', wrap=True)
    r = PAG_R1 + 2
    celda(ws, f"B{r}", "Total abonos (COP)", bold=True, fill=FILL_TOT)
    celda(ws, f"C{r}", f"=SUM(C{PAG_R0}:C{PAG_R1})", fmt=COP, bold=True, fill=FILL_TOT)
    ws[f"D{r + 1}"] = "Nota: si hay varios abonos el mismo día, la hoja TRAMOS los trata como un solo tramo; registrar un abono por fecha (control de AUDITORIA)."
    ws[f"D{r + 1}"].font = font(False, "595959", 9, italic=True)
    ws.freeze_panes = "C6"
    anchos(ws, {"A": 6, "B": 14, "C": 18, "D": 22, "E": 12, "F": 20, "G": 20, "H": 20, "I": 20, "J": 20, "K": 20, "L": 48})


# ----------------------------------------------------------------- TRAMOS
def _tramos(ws):
    titulo(ws, "LIQUIDACIÓN DETALLADA POR TRAMOS",
           "Un tramo por cada cambio de tasa, capital, abono, suspensión o cambio de año. Interés simple: capital × tasa × días / divisor. No se capitaliza.")
    cab = ["Nº periodo", "Fecha inicial", "Fecha final", "Días causados", "Año calendario",
           "Capital insoluto inicial", "Abonos en la fecha inicial", "Valor imputado a intereses",
           "Valor imputado a capital", "Capital insoluto base de cálculo", "Tipo de interés",
           "Tasa efectiva anual aplicable", "Divisor anual", "Suspensión de intereses",
           "Tasa simple del período (TEA × días / divisor)", "Interés causado", "Interés acumulado",
           "Intereses pendientes de pago", "Saldo total de la obligación", "Fundamento normativo",
           "Alerta de control", "Auxiliar: tasas que cubren el tramo", "Auxiliar: tasas pendientes en el tramo",
           "Tope legal de referencia (solo MORATORIO)"]
    encabezado(ws, 5, cab)
    ws.row_dimensions[5].height = 58
    for r in range(TRA_R0, TRA_R1 + 1):
        pv = r - 1
        if r == TRA_R0:
            b = (f'=IF(AND(ISNUMBER({P("s0")}),ISNUMBER({P("corte")})),'
                 f'IF({P("s0")}<={P("corte")},{P("s0")},""),"")')
            fa = f'=IF(B{r}="","",IF(ISNUMBER({P("capital")}),{P("capital")},"PENDIENTE"))'
            g_h = f'=IF(B{r}="","",MIN(G{r},0))'
            q = f'=IF(B{r}="","",IF(ISNUMBER(P{r}),P{r},"PENDIENTE"))'
            rr = f'=IF(B{r}="","",IF(AND(ISNUMBER(H{r}),ISNUMBER(P{r})),0-H{r}+P{r},"PENDIENTE"))'
        else:
            b = (f'=IF(B{pv}="","",IF(COUNTIF(AUX_PUNTOS!$A${AUX_R0}:$A${AUX_R1},">"&B{pv})=0,"",'
                 f'SMALL(AUX_PUNTOS!$A${AUX_R0}:$A${AUX_R1},COUNTIF(AUX_PUNTOS!$A${AUX_R0}:$A${AUX_R1},"<="&B{pv})+1)))')
            fa = f'=IF(B{r}="","",IF(ISNUMBER(J{pv}),J{pv},"PENDIENTE"))'
            g_h = f'=IF(B{r}="","",IF(ISNUMBER(R{pv}),MIN(G{r},R{pv}),"PENDIENTE"))'
            q = f'=IF(B{r}="","",IF(AND(ISNUMBER(P{r}),ISNUMBER(Q{pv})),Q{pv}+P{r},"PENDIENTE"))'
            rr = f'=IF(B{r}="","",IF(AND(ISNUMBER(H{r}),ISNUMBER(P{r}),ISNUMBER(R{pv})),R{pv}-H{r}+P{r},"PENDIENTE"))'
        c_ = f'=IF(B{r}="","",IF(B{r+1}="",{P("corte")},B{r+1}-1))'
        d = (f'=IF(B{r}="","",MAX(0,C{r}-B{r}+1-IF({P("ini_inc")}="No",1,0)-IF({P("fin_inc")}="No",1,0)))')
        e = f'=IF(B{r}="","",YEAR(B{r}))'
        g = f'=IF(B{r}="","",SUMIFS({PAG_G()},{PAG_B()},B{r}))'
        h = g_h
        i = f'=IF(B{r}="","",IF(ISNUMBER(H{r}),G{r}-H{r},"PENDIENTE"))'
        j = f'=IF(B{r}="","",IF(AND(ISNUMBER(F{r}),ISNUMBER(I{r})),F{r}-I{r},"PENDIENTE"))'
        k = f'=IF(B{r}="","",IF({P("tipo")}="","PENDIENTE",{P("tipo")}))'
        l = (f'=IF(B{r}="","",IF(V{r}=0,"SIN TASA",IF(V{r}>1,"SOLAPADA",IF(W{r}>0,"PENDIENTE",'
             f'SUMIFS({TAS("R")},{TAS("B")},"<="&B{r},{TAS("C")},">="&B{r})*IF(ISNUMBER({P("factor")}),{P("factor")},1)'
             f'+IF(ISNUMBER({P("puntos")}),{P("puntos")},0)))))')
        m = (f'=IF(B{r}="","",IF({P("divisor")}="AÑO CALENDARIO",DATE(E{r},12,31)-DATE(E{r},1,1)+1,'
             f'IF(ISNUMBER({P("divisor")}),{P("divisor")},"PENDIENTE")))')
        n = (f'=IF(B{r}="","",IF(AND(ISNUMBER({P("susp_ini")}),ISNUMBER({P("susp_fin")})),'
             f'IF(AND(B{r}>={P("susp_ini")},B{r}<={P("susp_fin")}),"Sí","No"),"No"))')
        o = f'=IF(B{r}="","",IF(AND(ISNUMBER(L{r}),ISNUMBER(M{r})),L{r}*D{r}/M{r},"PENDIENTE"))'
        p_ = (f'=IF(B{r}="","",IF(N{r}="Sí",0,IF(AND(ISNUMBER(J{r}),ISNUMBER(O{r})),'
              f'ROUND(J{r}*O{r},IF({P("redondeo")}="Entero",0,2)),"PENDIENTE")))')
        s = f'=IF(B{r}="","",IF(AND(ISNUMBER(J{r}),ISNUMBER(R{r})),J{r}+R{r},"PENDIENTE"))'
        t = f'=IF(B{r}="","","Véase FUNDAMENTOS (criterios 1 a 23)")'
        u = (f'=IF(B{r}="","",IF(V{r}=0,"SIN TASA",IF(V{r}>1,"SOLAPAMIENTO",IF(W{r}>0,"TASA PENDIENTE",'
             f'IF(NOT(ISNUMBER(R{r})),"PENDIENTE",IF(J{r}<0,"ABONO EXCEDE SALDO",'
             f'IF(X{r}="SIN IBC","TOPE NO VERIFICABLE",IF(AND(ISNUMBER(X{r}),ISNUMBER(L{r})),'
             f'IF(L{r}>X{r},"SUPERA TOPE LEGAL","OK"),"OK"))))))))')
        v = f'=IF(B{r}="","",COUNTIFS({TAS("B")},"<="&B{r},{TAS("C")},">="&B{r}))'
        w = f'=IF(B{r}="","",COUNTIFS({TAS("B")},"<="&B{r},{TAS("C")},">="&B{r},{TAS("S")},1))'
        x = (f'=IF(B{r}="","",IF({P("tipo")}<>"MORATORIO","",IF(V{r}<>1,"",'
             f'IF(SUMIFS({TAS("H")},{TAS("B")},"<="&B{r},{TAS("C")},">="&B{r})=0,"SIN IBC",'
             f'SUMIFS({TAS("H")},{TAS("B")},"<="&B{r},{TAS("C")},">="&B{r})))))')
        formulas = {"A": f'=IF(B{r}="","",ROW()-5)', "B": b, "C": c_, "D": d, "E": e, "F": fa, "G": g,
                    "H": h, "I": i, "J": j, "K": k, "L": l, "M": m, "N": n, "O": o, "P": p_, "Q": q,
                    "R": rr, "S": s, "T": t, "U": u, "V": v, "W": w, "X": x}
        fmts = {"A": DIAS, "B": DATE_F, "C": DATE_F, "D": DIAS, "E": "0", "F": COP, "G": COP, "H": COP,
                "I": COP, "J": COP, "L": PCT4, "M": "0", "O": PCT4, "P": COP, "Q": COP, "R": COP,
                "S": COP, "X": PCT4, "V": DIAS, "W": DIAS}
        for col, fx in formulas.items():
            celda(ws, f"{col}{r}", fx, fmt=fmts.get(col), wrap=(col in "TU"))
    ws.conditional_formatting.add(f"U{TRA_R0}:U{TRA_R1}", FormulaRule(formula=[f'AND(U{TRA_R0}<>"",U{TRA_R0}="OK")'], fill=FILL_OK))
    ws.conditional_formatting.add(f"U{TRA_R0}:U{TRA_R1}", FormulaRule(formula=[f'AND(U{TRA_R0}<>"",U{TRA_R0}<>"OK")'], fill=FILL_BAD))
    ws.freeze_panes = "C6"
    ws.auto_filter.ref = f"A5:X{TRA_R1}"
    ws.print_title_rows = "5:5"
    anchos(ws, {"A": 8, "B": 12, "C": 12, "D": 9, "E": 9, "F": 18, "G": 16, "H": 16, "I": 16, "J": 18,
                "K": 14, "L": 14, "M": 10, "N": 11, "O": 14, "P": 16, "Q": 16, "R": 16, "S": 18,
                "T": 22, "U": 22, "V": 11, "W": 11, "X": 14})


def PAG_G():
    return f"PAGOS!$C${PAG_R0}:$C${PAG_R1}"


def PAG_B():
    return f"PAGOS!$B${PAG_R0}:$B${PAG_R1}"


# ----------------------------------------------------------------- AUX
def _aux(ws):
    titulo(ws, "AUXILIAR: PUNTOS DE CORTE (no editar)",
           "Fechas candidatas a inicio de tramo: inicio de cada tasa, día siguiente al fin de cada tasa, cada abono, suspensión y fin de suspensión.")
    s0, corte = P("s0"), P("corte")
    ws["A1"].value = "AUXILIAR: PUNTOS DE CORTE (no editar)"
    for i in range(40):
        r = AUX_R0 + i
        t = TAS_R0 + i
        ws[f"A{r}"] = (f'=IF(AND(ISNUMBER(TASAS!$B${t}),ISNUMBER({s0}),ISNUMBER({corte})),'
                       f'IF(AND(TASAS!$B${t}>{s0},TASAS!$B${t}<={corte}),TASAS!$B${t},""),"")')
    for i in range(40):
        r = AUX_R0 + 40 + i
        t = TAS_R0 + i
        ws[f"A{r}"] = (f'=IF(AND(ISNUMBER(TASAS!$C${t}),ISNUMBER({s0}),ISNUMBER({corte})),'
                       f'IF(AND(TASAS!$C${t}+1>{s0},TASAS!$C${t}+1<={corte}),TASAS!$C${t}+1,""),"")')
    for i in range(50):
        r = AUX_R0 + 80 + i
        p = PAG_R0 + i
        ws[f"A{r}"] = (f'=IF(AND(ISNUMBER(PAGOS!$B${p}),ISNUMBER({s0}),ISNUMBER({corte})),'
                       f'IF(AND(PAGOS!$B${p}>{s0},PAGOS!$B${p}<={corte}),PAGOS!$B${p},""),"")')
    r = AUX_R0 + 130
    ws[f"A{r}"] = (f'=IF(AND(ISNUMBER({P("susp_ini")}),ISNUMBER({s0}),ISNUMBER({corte})),'
                   f'IF(AND({P("susp_ini")}>{s0},{P("susp_ini")}<={corte}),{P("susp_ini")},""),"")')
    ws[f"A{r + 1}"] = (f'=IF(AND(ISNUMBER({P("susp_fin")}),ISNUMBER({s0}),ISNUMBER({corte})),'
                       f'IF(AND({P("susp_fin")}+1>{s0},{P("susp_fin")}+1<={corte}),{P("susp_fin")}+1,""),"")')
    for row in ws.iter_rows(min_row=AUX_R0, max_row=AUX_R1, min_col=1, max_col=1):
        for c in row:
            c.number_format = DATE_F
            c.font = font(False, "595959", 9)
    ws.column_dimensions["A"].width = 16


# ----------------------------------------------------------------- INDEXACION
def _indexacion(ws):
    titulo(ws, "INDEXACIÓN Y ACTUALIZACIÓN MONETARIA",
           "Módulo independiente. Solo procede si PARAMETROS C29 = Sí. Fórmula: valor actualizado = valor histórico × (IPC final / IPC inicial).")
    filas = [
        (4, "Valor histórico (COP)", None, COP, True, "Valor sobre el que se pide actualizar."),
        (5, "Fecha inicial", None, DATE_F, True, "Fecha del valor histórico."),
        (6, "Fecha final", None, DATE_F, True, "Fecha de corte de la actualización."),
        (7, "IPC inicial (índice DANE, serie oficial)", None, "0.0000", True, "Índice del mes de la fecha inicial. Series comparables (misma base)."),
        (8, "IPC final (índice DANE, serie oficial)", None, "0.0000", True, "Índice del mes de la fecha final."),
        (9, "Procede indexación (de PARAMETROS C29)", f'=IF({P("indexa")}="Sí","Sí","No")', None, False, "Vinculado. Cambiar en PARAMETROS."),
        (10, "Factor de actualización", '=IF(AND(ISNUMBER(C7),ISNUMBER(C8)),IF(C7>0,C8/C7,"PENDIENTE"),"PENDIENTE")', "0.000000", False, "IPC final / IPC inicial."),
        (11, "Valor actualizado (COP)", '=IF(AND(ISNUMBER(C4),ISNUMBER(C10)),C4*C10,"PENDIENTE")', COP, False, "Valor histórico × factor."),
        (12, "Diferencia por indexación (COP)", '=IF(ISNUMBER(C11),C11-C4,"PENDIENTE")', COP, False, "Valor actualizado menos valor histórico."),
        (13, "Fuente oficial consultada", None, None, True, "Ej.: DANE, serie de IPC consultada, fecha de consulta. Sin fuente no se usa el valor."),
        (14, "Fundamento jurídico", None, None, True, "Norma o providencia que autoriza la indexación. Ninguna se cita en esta versión sin verificación."),
        (15, "Control de compatibilidad con intereses moratorios",
         '=IF(C9<>"Sí","NO APLICA (no procede según PARAMETROS)",IF(AND(ISNUMBER(RESUMEN!C15),RESUMEN!C15>0),"REVISAR: NO ACUMULAR INDEXACIÓN CON INTERESES MORATORIOS SIN FUNDAMENTO","REVISAR: VERIFICAR COMPATIBILIDAD JURÍDICA"))',
         None, False, "No se acumulan automáticamente indexación e intereses moratorios."),
        (16, "Control de periodo",
         '=IF(AND(ISNUMBER(C5),ISNUMBER(C6)),IF(C6>C5,"OK","REVISAR: la fecha final debe ser posterior a la inicial"),"PENDIENTE")',
         None, False, "Periodos comparables y jurídicamente pertinentes."),
    ]
    for r, etiqueta, valor, fmt, entrada, nota in filas:
        celda(ws, f"A{r}", etiqueta, wrap=True)
        ws[f"A{r}"].font = font(True)
        celda(ws, f"C{r}", valor, fmt=fmt, entrada=entrada)
        celda(ws, f"D{r}", nota, wrap=True)
        ws.row_dimensions[r].height = 30
    anchos(ws, {"A": 46, "B": 2, "C": 30, "D": 70})


# ----------------------------------------------------------------- RESUMEN
def _resumen(ws):
    titulo(ws, "RESUMEN EJECUTIVO DE LA LIQUIDACIÓN",
           "Todos los resultados provienen de las demás hojas. Ninguna cifra de este resumen es definitiva sin revisión del abogado.")
    n = "COUNT(TRAMOS!$A$6:$A$65)"
    neg = 'COUNTIF(TRAMOS!$J$6:$J$65,"<0")+COUNTIF(TRAMOS!$R$6:$R$65,"<0")'
    bloq = f'IF({neg}>0,"BLOQUEADO: SALDO NEGATIVO",'
    filas = [
        (4, "Radicado judicial", f'=IF({P("rad")}="","PENDIENTE",{P("rad")})', None),
        (5, "Despacho judicial", f'=IF({P("desp")}="","PENDIENTE",{P("desp")})', None),
        (6, "Acreedor o demandante", f'=IF({P("acr")}="","PENDIENTE",{P("acr")})', None),
        (7, "Deudor o demandado", f'=IF({P("deu")}="","PENDIENTE",{P("deu")})', None),
        (8, "Naturaleza de la obligación", f'=IF({P("nat")}="","PENDIENTE",{P("nat")})', None),
        (9, "Tipo de interés liquidado", f'=IF({P("tipo")}="","PENDIENTE",{P("tipo")})', None),
        (10, "Régimen jurídico aplicable", '="Véase FUNDAMENTOS. Verificación de normas y tasas pendiente."', None),
        (11, "Capital inicial (COP)", f'=IF(ISNUMBER({P("capital")}),{P("capital")},"PENDIENTE")', COP),
        (12, "Capital pendiente (COP)", f'=IF({n}=0,"PENDIENTE",{bloq}INDEX({TRA("J")},{n})))', COP),
        (13, "Total intereses causados del tipo seleccionado (COP)",
         f'=IF(OR({n}=0,COUNTIF({TRA("P")},"PENDIENTE")>0),"PENDIENTE",{bloq}SUM({TRA("P")})))', COP),
        (14, "Intereses remuneratorios causados (COP)", f'=IF({P("tipo")}="REMUNERATORIO",C13,"NO APLICA")', COP),
        (15, "Intereses moratorios causados (COP)", f'=IF({P("tipo")}="MORATORIO",C13,"NO APLICA")', COP),
        (16, "Intereses pendientes de pago (COP)", f'=IF({n}=0,"PENDIENTE",{bloq}INDEX({TRA("R")},{n})))', COP),
        (17, "Indexación monetaria, diferencia (COP)", '=IF(PARAMETROS!$C$29="Sí",INDEXACION!$C$12,"NO APLICA")', COP),
        (18, "Total de abonos dentro del periodo liquidado (COP)", f'=SUMIFS(PAGOS!$C${PAG_R0}:$C${PAG_R1},PAGOS!$E${PAG_R0}:$E${PAG_R1},">0")', COP),
        (19, "Costas y agencias en derecho aprobadas (COP)", f'=IF(ISNUMBER({P("costas")}),{P("costas")},"NO INFORMADAS")', COP),
        (20, "Valor total de la obligación pendiente, sin indexación ni costas (COP)",
         '=IF(AND(ISNUMBER(C12),ISNUMBER(C16)),C12+C16,"PENDIENTE")', COP),
        (21, "Fecha de corte", f'=IF(ISNUMBER({P("corte")}),{P("corte")},"PENDIENTE")', DATE_F),
        (22, "Estado de validación de la liquidación",
         '=IF(OR(C23>0,C26>0),"ROJO: LIQUIDACIÓN INCOMPLETA O CON ERRORES. NO PRESENTAR.",'
         'IF(OR(C24>0,C25>0),"AMARILLO: TASAS O TRAMOS PENDIENTES. NO PRESENTAR COMO DEFINITIVA.",'
         '"AMARILLO: CÁLCULO CONSISTENTE. REVISIÓN Y FIRMA DEL ABOGADO PENDIENTES. NO ES LIQUIDACIÓN DEFINITIVA."))', None),
        (23, "Datos indispensables faltantes (de 6)",
         f'=COUNTBLANK({P("nat")})+COUNTBLANK({P("tipo")})+COUNTBLANK({P("s0")})+COUNTBLANK({P("corte")})+COUNTBLANK({P("capital")})+COUNTBLANK({P("divisor")})', DIAS),
        (24, "Periodos de tasa pendientes de valor", f'=COUNTIF({TAS("S")},1)', DIAS),
        (25, "Alertas en tramos (sin tasa, solapadas, superan tope, excedan saldo)",
         '=COUNTIF(TRAMOS!$U$6:$U$65,"SIN TASA")+COUNTIF(TRAMOS!$U$6:$U$65,"SOLAPAMIENTO")+COUNTIF(TRAMOS!$U$6:$U$65,"TASA PENDIENTE")'
         '+COUNTIF(TRAMOS!$U$6:$U$65,"ABONO EXCEDE SALDO")+COUNTIF(TRAMOS!$U$6:$U$65,"SUPERA TOPE LEGAL")'
         '+COUNTIF(TRAMOS!$U$6:$U$65,"TOPE NO VERIFICABLE")+COUNTIF(TRAMOS!$U$6:$U$65,"PENDIENTE")', DIAS),
        (26, "Controles de AUDITORIA en rojo", '=COUNTIF(AUDITORIA!$E$6:$E$40,"ROJO")', DIAS),
    ]
    encabezado(ws, 3, ["Concepto", "Valor"], col0=2)
    for r, etiqueta, fx, fmt in filas:
        celda(ws, f"B{r}", etiqueta, wrap=True)
        celda(ws, f"C{r}", fx, fmt=fmt, bold=(r in (12, 16, 20, 22)), fill=(FILL_TOT if r in (12, 16, 20) else None), wrap=(r == 22))
        ws.row_dimensions[r].height = 30 if r != 22 else 45
    ws.conditional_formatting.add("C22", FormulaRule(formula=['LEFT(C22,5)="ROJO:"'], fill=FILL_BAD))
    ws.conditional_formatting.add("C22", FormulaRule(formula=['LEFT(C22,8)="AMARILLO"'], fill=FILL_WARN))
    anchos(ws, {"A": 2, "B": 62, "C": 60})


# ----------------------------------------------------------------- AUDITORIA
def _auditoria(ws):
    titulo(ws, "AUDITORÍA Y CONTROL DE ERRORES",
           "Verde: validación satisfactoria. Amarillo: revisión o confirmación pendiente. Rojo: error o dato que impide validar la liquidación.")
    encabezado(ws, 5, ["Nº", "Control", "Resultado", "Indicador", "Criterio y nota"])
    s0, corte = P("s0"), P("corte")
    ini, fin = P("ini_inc"), P("fin_inc")
    ctrl = [
        ("Fecha inicial de causación anterior o igual a la fecha de corte",
         f'=IF(AND(ISNUMBER({s0}),ISNUMBER({corte})),IF({s0}<={corte},"Correcta","Inconsistente"),"Dato indispensable faltante")',
         '=IF(C{r}="Correcta","VERDE","ROJO")', "Inconsistencia o dato faltante impide validar."),
        ("Fechas de referencia no informadas (origen, exigibilidad, mora, sentencia, ejecutoria, radicado)",
         f'=COUNTBLANK({P("origen")})+COUNTBLANK({P("exig")})+COUNTBLANK({P("mora")})+COUNTBLANK({P("sent")})+COUNTBLANK({P("ejec")})+COUNTBLANK({P("rad")})',
         '=IF(C{r}=0,"VERDE","AMARILLO")', "Revisar con el expediente antes de presentar."),
        ("Secuencia de fechas (origen ≤ exigibilidad; sentencia ≤ ejecutoria)",
         f'=IF(AND(ISNUMBER({P("origen")}),ISNUMBER({P("exig")}),ISNUMBER({P("sent")}),ISNUMBER({P("ejec")})),IF(AND({P("origen")}<={P("exig")},{P("sent")}<={P("ejec")}),"Correcta","Inconsistente"),"Dato pendiente")',
         '=IF(C{r}="Correcta","VERDE",IF(C{r}="Dato pendiente","AMARILLO","ROJO"))', "Fechas inconsistentes."),
        ("Periodos de tasa sin valor calculable",
         f'=COUNTIF({TAS("S")},1)', '=IF(C{r}=0,"VERDE","ROJO")', "Tasas inexistentes o sin cargar."),
        ("Tasas cargadas sin datos de verificación completos",
         f'=COUNTIF({TAS("P")},"PENDIENTE DE VERIFICACIÓN")', '=IF(C{r}=0,"VERDE","AMARILLO")', "Falta resolución, enlace u oficial de verificación."),
        ("Cobertura de tramos: días sin tasa o con tasas solapadas",
         '=COUNTIF(TRAMOS!$U$6:$U$65,"SIN TASA")+COUNTIF(TRAMOS!$U$6:$U$65,"SOLAPAMIENTO")', '=IF(C{r}=0,"VERDE","ROJO")', "Periodos omitidos o duplicados por tasa."),
        ("Días liquidados frente al periodo teórico (diferencia; cero = correcto)",
         f'=IF(AND(ISNUMBER({s0}),ISNUMBER({corte})),SUM(TRAMOS!$D$6:$D$65)-({corte}-{s0}+1-IF({ini}="No",1,0)-IF({fin}="No",1,0)),"Sin datos")',
         '=IF(ISNUMBER(C{r}),IF(C{r}=0,"VERDE","ROJO"),"ROJO")', "Detecta días liquidados dos veces u omitidos."),
        ("Inicios de tramo no crecientes (periodos duplicados o desordenados)",
         '=SUMPRODUCT((TRAMOS!$B$7:$B$65<>"")*(TRAMOS!$B$7:$B$65<=TRAMOS!$B$6:$B$64))', '=IF(C{r}=0,"VERDE","ROJO")', "Cero es lo esperado."),
        ("Errores de fórmula o de referencia en las hojas de cálculo",
         '=SUMPRODUCT(--ISERROR(TRAMOS!$A$6:$X$65))+SUMPRODUCT(--ISERROR(TASAS!$A$6:$S$45))+SUMPRODUCT(--ISERROR(PAGOS!$A$6:$L$55))+SUMPRODUCT(--ISERROR(RESUMEN!$C$11:$C$25))+SUMPRODUCT(--ISERROR(INDEXACION!$C$4:$C$16))',
         '=IF(C{r}=0,"VERDE","ROJO")', "Los errores no se ocultan con ceros."),
        ("Tasas superiores al tope legal de referencia (solo tipo MORATORIO)",
         '=COUNTIF(TRAMOS!$U$6:$U$65,"SUPERA TOPE LEGAL")+COUNTIF(TRAMOS!$U$6:$U$65,"TOPE NO VERIFICABLE")', '=IF(C{r}=0,"VERDE","ROJO")', "Tope: IBC × 1,5 (verificar texto del art. 884 C.Co. y de la SFC)."),
        ("Tasas equivalentes del periodo calculadas sin error (tasa × días / divisor)",
         f'=COUNTIF({TRA("O")},"PENDIENTE")', '=IF(C{r}=0,"VERDE","ROJO")', "Interés simple. Sin conversión de tasa efectiva a diaria en esta versión."),
        ("Capitalización no autorizada (capital que aumenta o abonos negativos)",
         f'=SUMPRODUCT(ISNUMBER({TRA("J")})*({TRA("J")}>{TRA("F")}))+COUNTIF(PAGOS!$C${PAG_R0}:$C${PAG_R1},"<0")',
         '=IF(C{r}=0,"VERDE","ROJO")', "Los intereses no se incorporan al capital."),
        ("Saldos negativos injustificados",
         f'=COUNTIF({TRA("J")},"<0")+COUNTIF({TRA("R")},"<0")', '=IF(C{r}=0,"VERDE","ROJO")', "Revisar abonos y su imputación."),
        ("Abonos fuera de rango, sin fecha o sin valor",
         f'=COUNTIF(PAGOS!$E${PAG_R0}:$E${PAG_R1},0)+COUNTIFS(PAGOS!$C${PAG_R0}:$C${PAG_R1},"<>",PAGOS!$B${PAG_R0}:$B${PAG_R1},"")',
         '=IF(C{r}=0,"VERDE","ROJO")', "Los abonos deben caer dentro del periodo liquidado."),
        ("Abonos del mismo día (registrar un abono por fecha)",
         f'=SUMPRODUCT((PAGOS!$B${PAG_R0}:$B${PAG_R1}<>"")*(COUNTIF(PAGOS!$B${PAG_R0}:$B${PAG_R1},PAGOS!$B${PAG_R0}:$B${PAG_R1})>1))',
         '=IF(C{r}=0,"VERDE","AMARILLO")', "Consolidar en una fila por fecha."),
        ("Abonos que exceden el saldo de la obligación",
         '=COUNTIF(TRAMOS!$U$6:$U$65,"ABONO EXCEDE SALDO")', '=IF(C{r}=0,"VERDE","ROJO")', "Verificar el valor del abono y la fecha."),
        ("Diferencias entre subtotales y saldo consolidado (suma de tramos frente al resumen)",
         '=IF(COUNT(TRAMOS!$A$6:$A$65)=0,"Sin datos",IF(AND(ISNUMBER(RESUMEN!C12),ISNUMBER(RESUMEN!C13),ISNUMBER(RESUMEN!C16),ISNUMBER(' + P("capital") + ')),ROUND(ABS(RESUMEN!C13-SUM(TRAMOS!$P$6:$P$65))+ABS(RESUMEN!C16-INDEX(TRAMOS!$R$6:$R$65,COUNT(TRAMOS!$A$6:$A$65)))+ABS(RESUMEN!C12-(' + P("capital") + '-SUM(TRAMOS!$I$6:$I$65))),2),"Pendiente"))',
         '=IF(ISNUMBER(C{r}),IF(C{r}=0,"VERDE","ROJO"),"ROJO")', "Cero es lo esperado."),
        ("Capacidad de tramos suficiente (60 tramos disponibles)",
         f'=IF(ISNUMBER(TRAMOS!$B$65),IF(COUNTIF(AUX_PUNTOS!$A${AUX_R0}:$A${AUX_R1},">"&TRAMOS!$B$65)>0,"Excedida","Suficiente"),"Suficiente")',
         '=IF(C{r}="Suficiente","VERDE","ROJO")', "Si se excede, ampliar filas de TRAMOS antes de presentar."),
        ("Periodo de suspensión coherente",
         f'=IF(AND(ISNUMBER({P("susp_ini")}),ISNUMBER({P("susp_fin")})),IF({P("susp_fin")}>={P("susp_ini")},"Correcta","Inconsistente"),IF(OR(ISNUMBER({P("susp_ini")}),ISNUMBER({P("susp_fin")})),"Incompleta","No aplica"))',
         '=IF(OR(C{r}="Correcta",C{r}="No aplica"),"VERDE","ROJO")', "Suspensión sin fecha completa impide validar."),
        ("Duplicidad entre intereses moratorios e indexación",
         f'=IF({P("indexa")}="Sí",IF(AND(ISNUMBER(RESUMEN!C15),RESUMEN!C15>0),"Revisar: no acumular","Sin moratorios"),"No aplica")',
         '=IF(C{r}="Revisar: no acumular","AMARILLO","VERDE")', "Decisión jurídica previa a la acumulación."),
        ("Indexación: factor calculado con IPC oficiales",
         f'=IF({P("indexa")}="Sí",IF(ISNUMBER(INDEXACION!C10),"Factor calculado","IPC pendiente"),"No aplica")',
         '=IF(C{r}="IPC pendiente","ROJO","VERDE")', "Sin IPC oficiales no se incluye indexación."),
        ("Liquidación anterior en firme informada (punto de partida)",
         f'=IF(LEN({P("anterior")})>0,"Informada","No informada")', '=IF(C{r}="Informada","VERDE","AMARILLO")', "Confirmar que el capital de partida coincide."),
        ("Costas y agencias aprobadas informadas (cuando corresponda)",
         f'=IF(ISNUMBER({P("costas")}),"Informadas","No informadas")', '=IF(C{r}="Informadas","VERDE","AMARILLO")', "Solo si existe aprobación en el expediente."),
        ("Datos indispensables completos",
         '=RESUMEN!C23', '=IF(C{r}=0,"VERDE","ROJO")', "Nat., tipo, fecha inicial, corte, capital y divisor."),
    ]
    r = 6
    for i, (nombre, fc, fe, nota) in enumerate(ctrl, start=1):
        celda(ws, f"A{r}", i, fmt=DIAS)
        celda(ws, f"B{r}", nombre, wrap=True)
        celda(ws, f"C{r}", fc, wrap=True)
        celda(ws, f"D{r}", fe.replace("{r}", str(r)), bold=True)
        celda(ws, f"E{r}", nota, wrap=True)
        ws.row_dimensions[r].height = 32
        r += 1
    for rng in [f"D6:D{r - 1}"]:
        ws.conditional_formatting.add(rng, FormulaRule(formula=['D6="VERDE"'], fill=FILL_OK))
        ws.conditional_formatting.add(rng, FormulaRule(formula=['D6="AMARILLO"'], fill=FILL_WARN))
        ws.conditional_formatting.add(rng, FormulaRule(formula=['D6="ROJO"'], fill=FILL_BAD))
    anchos(ws, {"A": 6, "B": 56, "C": 30, "D": 14, "E": 52})
    ws.freeze_panes = "A6"


# ----------------------------------------------------------------- FUNDAMENTOS
def _fundamentos(ws):
    titulo(ws, "FUNDAMENTOS JURÍDICOS Y CRITERIOS APLICADOS",
           "Estado de verificación al 2 de diciembre de 2026, con las fuentes consultadas. Ningún criterio figura como verificado sin fuente oficial leída.")
    encabezado(ws, 4, ["Nº", "Criterio", "Regla aplicada en el libro", "Norma o fuente", "Estado de verificación", "Pendiente de confirmación"])
    F = [
        (1, "Régimen jurídico según naturaleza y tipo", "Un tipo de interés por hoja; la naturaleza se registra para trazabilidad.", "Código Civil; Código de Comercio; Ley 1564 de 2012; Ley 1437 de 2011 según el caso.", "NO VERIFICADO", "Determinar la norma aplicable según la providencia y el título."),
        (2, "Constitución en mora", "Fecha de mora informada; no altera el cálculo en esta versión.", "Art. 1608 C.C.", "NO VERIFICADO (texto no leído)", "Confirmar el texto oficial y si la mora altera el inicio de causación."),
        (3, "Interés legal civil", "Constante de TASAS C4 (6 % anual), sin aplicación automática.", "Art. 1617 C.C.", "PARCIAL. Existencia y contenido general confirmados en fuentes secundarias; texto oficial no leído.", "Confirmar en SUIN Juriscol o Función Pública. Verificar si la tasa fue modificada."),
        (4, "Prohibición de intereses sobre intereses", "No se capitalizan intereses: la base de cálculo es solo el capital insoluto.", "Art. 1617 regla 3.ª C.C. y art. 72 Ley 45 de 1990 (según fuentes secundarias).", "PARCIAL. Referencia encontrada en fuentes secundarias; texto no leído.", "Confirmar texto y alcance de la regla frente a la providencia."),
        (5, "Imputación de pagos", "Primero a intereses pendientes, después a capital (MIN del abono y los intereses pendientes).", "Art. 1653 C.C.", "NO VERIFICADO (texto no leído en esta sesión)", "Confirmar texto y orden de imputación con la providencia; si la providencia fija otro orden, cambiar la fórmula de TRAMOS H."),
        (6, "Intereses comerciales remuneratorios y moratorios", "Remuneratorio: IBC certificado. Moratorio: tope de referencia 1,5 veces el IBC en TASAS H.", "Art. 884 C.Co., modificado por la Ley 510 de 1999 (número de artículo de la Ley no confirmado).", "PARCIAL. Tope de 1,5 veces confirmado en concepto de la SFC y fuente secundaria.", "Confirmar texto vigente y el alcance del tope en intereses de plazo."),
        (7, "Restricción de intereses sobre intereses en el ámbito comercial", "No se capitalizan intereses.", "Art. 886 C.Co.", "NO VERIFICADO", "Confirmar texto."),
        (8, "Liquidación y actualización del crédito", "Estructura de tramos y de imputación.", "Art. 446 Ley 1564 de 2012 (CGP).", "NO VERIFICADO", "Confirmar texto y procedimiento de traslado."),
        (9, "Intereses en condenas y conciliaciones contencioso-administrativas", "No aplicado. Solo si el asunto está sometido al CPACA.", "Arts. 192 y 195 Ley 1437 de 2011.", "NO VERIFICADO", "Confirmar aplicabilidad."),
        (10, "Intereses moratorios pensionales", "No aplicado. Solo si la obligación es pensional.", "Art. 141 Ley 100 de 1993.", "NO VERIFICADO", "Confirmar aplicabilidad."),
        (11, "Intereses tributarios", "No aplicado. Solo si la obligación es tributaria.", "Arts. 634 y 635 Estatuto Tributario.", "NO VERIFICADO", "Confirmar aplicabilidad."),
        (12, "Límite penal de la usura", "Se usa como referencia del tope de 1,5 veces el IBC.", "Art. 305 Código Penal (según fuentes secundarias).", "PARCIAL. Referencia en fuentes secundarias; texto no leído.", "Confirmar texto. No constituye juicio penal."),
        (13, "Tasas de interés bancario corriente", "Un valor por periodo de vigencia y modalidad de crédito.", "Superintendencia Financiera de Colombia, certificación mensual del IBC.", "PARCIAL. Existencia del sistema de publicación confirmada; los valores deben tomarse de cada publicación oficial.", "Cargar cada valor desde la publicación de la SFC que corresponda al mes, con su resolución y enlace."),
        (14, "Divisor anual", "360, 365, 366 o año calendario, según la elección de PARAMETROS C19.", "Criterio de cálculo; no es una norma.", "CRITERIO A JUSTIFICAR", "Justificar con la providencia o la metodología aplicada por el despacho."),
        (15, "Tratamiento del día inicial y final", "Vacío = se incluye. Duración = días inclusivos menos exclusiones.", "Criterio; no fijado en esta plantilla.", "CRITERIO A JUSTIFICAR", "Confirmar en la providencia."),
        (16, "Suspensión de intereses", "Un periodo de suspensión; días sin interés. Se cuentan en días pero el interés es cero.", "Según providencia.", "CRITERIO A JUSTIFICAR", "Confirmar fundamento de la suspensión."),
        (17, "Indexación", "Factor IPC final / IPC inicial en INDEXACION; no se suma automáticamente a moratorios.", "Fórmula del encargo; fuente de IPC: DANE.", "PENDIENTE. Fundamento jurídico no verificado.", "Verificar si procede en el caso y su compatibilidad con intereses moratorios. No se cita jurisprudencia en esta versión."),
        (18, "Jurisprudencia aplicable", "No se incluye ninguna sentencia.", "Corte Constitucional, Corte Suprema de Justicia y Consejo de Estado.", "PENDIENTE. Se encontraron referencias de la Corte Constitucional (sentencias C-367 de 1995 y C-485 de 1995) cuyo contenido no fue leído.", "Buscar en relatoría oficial. No citar ninguna sentencia sin número, fecha y texto verificados."),
        (19, "Día del pago y capital que devenga intereses", "El abono se aplica al inicio del día de pago: los intereses de ese día se causan sobre el capital ya reducido.", "Criterio de cálculo; no fijado por norma en esta versión.", "CRITERIO A JUSTIFICAR", "Confirmar con la providencia si el día de pago devenga interés sobre el capital anterior o el reducido."),
        (20, "DECISIÓN: conversión de tasas efectivas anuales", "Intereses sobre capital: interés simple = capital × TEA × días / divisor. La TEA certificada se usa como tasa anual. No se divide entre 12 ni se usa TNA/12, que devuelve 5,84 % para una TEA de 6 %.", "Concepto Superfinanciera 2006022407-002 (2006), aportado: una TEA no se divide entre 12. Manual de liquidación pág. 11-15. Prohibición de capitalizar: arts. 1617 regla 3 C.C. y 886 C.Co. (texto oficial pendiente).", "DECIDIDO en esta versión. Fundamento de la regla de no capitalización pendiente de texto oficial.", "Si la providencia ordena una tasa mensual nominal distinta, el abogado debe justificarlo y cambiar el método expresamente."),
        (21, "Tope de usura (1,5 veces el interés bancario corriente)", "TASAS H = IBC × 1,5; alerta si la tasa del tramo supera el tope en moratorios.", "Art. 884 C.Co. y art. 305 C.P., transcritos en el manual de liquidación (pág. 13). Certificación mensual de la Superfinanciera.", "TEXTO TRANSCRITO EN MANUAL. Pendiente de verificación en fuente oficial.", "Confirmar texto vigente del art. 884 C.Co. y del art. 305 C.P."),
        (22, "Interés judicial civil de 6 % efectivo anual", "Constante en TASAS C4 (6 %). Equivale a 0,4867 % mensual.", "Art. 2232 C.C., citado en el manual de liquidación (pág. 41-42). Antes se citaba el art. 1617, sin confirmar.", "CITADO EN MANUAL. Pendiente de verificación en fuente oficial.", "Confirmar si 2232 o 1617 es la norma aplicable y si el interés judicial aplica al caso."),
        (23, "Actualización de rentas (lucro cesante)", "Indemnización vencida y futura: i = (1+TEA)^(1/12) − 1 = 0,4868 % mensual. Es descuento financiero de flujos, no capitalización de una deuda.", "Manual de liquidación pág. 41-42 (fórmulas); plantillas X2 a X10 usan 0,4867 % escrito a mano.", "DECIDIDO. Fórmula exacta en el módulo; las plantillas deben reemplazar el valor escrito.", "Confirmar con la jurisprudencia aplicable el interés técnico del lucro cesante."),
    ]
    r = 5
    for fila in F:
        for i, v in enumerate(fila):
            c = ws.cell(row=r, column=i + 1, value=v)
            c.font = font(False)
            c.alignment = Alignment(wrap_text=True, vertical="top")
            c.border = BOX
        ws.row_dimensions[r].height = 75
        r += 1
    ws.freeze_panes = "A5"
    anchos(ws, {"A": 5, "B": 28, "C": 44, "D": 40, "E": 36, "F": 46})


# ----------------------------------------------------------------- GUIA
def _guia(ws):
    titulo(ws, "GUÍA DE UTILIZACIÓN Y NOTA DE CONFIRMACIÓN")
    lineas = [
        ("bold", "1. Finalidad"),
        ("", "Libro para liquidar capital e intereses de una obligación reconocida en título o providencia. Es un borrador de trabajo: no sustituye la revisión del abogado ni constituye liquidación aprobada."),
        ("bold", "2. Hojas"),
        ("", "RESUMEN: resultados consolidados y estado de validación. No editar."),
        ("", "PARAMETROS: todos los datos de entrada del proceso (celdas amarillas)."),
        ("", "TASAS: periodos de vigencia de cada tasa, con su resolución, norma, fuente y fecha de verificación."),
        ("", "TRAMOS: cálculo automático por tramos. Se generan solos a partir de fechas de tasa, abonos, suspensión y corte (hasta 60 tramos)."),
        ("", "PAGOS: abonos con fecha y valor, y su imputación."),
        ("", "INDEXACION: módulo independiente, solo si procede."),
        ("", "FUNDAMENTOS: criterios, normas y estado de verificación de cada uno."),
        ("", "AUDITORIA: controles automáticos con indicador verde, amarillo o rojo."),
        ("", "AUX_PUNTOS: cálculo auxiliar de fechas de corte. No editar."),
        ("bold", "3. Colores"),
        ("", "Amarillo con letra azul: dato de entrada. Gris: fórmula. Azul claro: totales. Verde, amarillo o rojo: resultado de control."),
        ("bold", "4. Procedimiento"),
        ("", "Paso 1. Completar PARAMETROS, con atención a naturaleza, tipo, fecha inicial de causación, fecha de corte, capital y divisor."),
        ("", "Paso 2. Cargar en TASAS cada periodo de vigencia, ordenado por fecha, con fuente oficial, resolución y fecha de verificación."),
        ("", "Paso 3. Registrar los abonos en PAGOS, un abono por fecha."),
        ("", "Paso 4. Revisar AUDITORIA. Resolver todo lo rojo y justificar todo lo amarillo."),
        ("", "Paso 5. Revisar RESUMEN y FUNDAMENTOS con el expediente y con la providencia. El estado de validación nunca es verde: la firma del abogado es la última revisión."),
        ("bold", "5. Limitaciones técnicas"),
        ("", "Interés simple sobre capital insoluto. No hay capitalización de intereses."),
        ("", "Un tipo de interés por libro. Si la obligación genera remuneratorios y moratorios, usar un libro por concepto."),
        ("", "Un único periodo de suspensión."),
        ("", "Hasta 60 tramos y 50 abonos. AUDITORIA avisa si se excede la capacidad."),
        ("", "Los abonos deben registrarse con una fila por fecha. Varios abonos el mismo día deben sumarse."),
        ("", "Las fórmulas usan funciones de Excel 2007 o posteriores. Sin macros ni vínculos externos."),
        ("bold", "6. Nota expresa sobre criterios que requieren confirmación antes de presentar"),
        ("", "a) Texto vigente y aplicabilidad de los arts. 192, 195, 1608, 1653 y 2232 C.C., 884 y 886 C.Co., 446 CGP, 141 Ley 100, 634 y 635 ET, 72 Ley 45 de 1990 y 305 C.P. (véase FUNDAMENTOS)."),
        ("", "b) Tasa de interés bancario corriente por periodo, modalidad y resolución de la SFC. Ninguna tasa de este libro ha sido cargada como verificada."),
        ("", "c) Divisor anual, inclusión de días inicial y final, criterio de redondeo e imputación de pagos (fijados por la providencia o el título)."),
        ("", "d) Fecha de constitución en mora y su efecto sobre el inicio de la causación."),
        ("", "e) Tope de 1,5 veces el IBC y su aplicación a intereses de plazo."),
        ("", "f) Indexación: procedencia, IPC del DANE y compatibilidad con intereses moratorios."),
        ("", "g) Jurisprudencia aplicable: ninguna sentencia se cita. Debe buscarse y verificarse en relatoría oficial."),
        ("", "h) Los datos de prueba del archivo de desarrollo son sintéticos y no corresponden a ningún proceso."),
        ("bold", "7. Advertencia"),
        ("", "Este libro no es una liquidación definitiva ni aprobada judicialmente. Debe presentarse solo después de la verificación de fuentes y de la revisión del abogado responsable."),
    ]
    r = 3
    for estilo, texto in lineas:
        c = ws.cell(row=r, column=2, value=texto)
        c.font = font(estilo == "bold", AZ if estilo == "bold" else "000000", 11 if estilo == "bold" else 10)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        if estilo != "bold" and len(texto) > 110:
            ws.row_dimensions[r].height = 28
        r += 1
    anchos(ws, {"A": 2, "B": 120})


# ----------------------------------------------------------------- DATOS DE PRUEBA
def _datos_prueba(wb):
    """Datos sintéticos para comprobar fórmulas. No son datos reales."""
    d = dt.datetime
    par = wb["PARAMETROS"]
    par[f"C{PR['rad']}"] = "PRUEBA-000"
    par[f"C{PR['nat']}"] = "CIVIL"
    par[f"C{PR['tipo']}"] = "REMUNERATORIO"
    par[f"C{PR['s0']}"] = d(2024, 1, 1)
    par[f"C{PR['corte']}"] = d(2024, 12, 31)
    par[f"C{PR['capital']}"] = 10000000
    par[f"C{PR['divisor']}"] = 365
    tas = wb["TASAS"]
    tas["B6"] = d(2024, 1, 1); tas["C6"] = d(2024, 6, 30); tas["D6"] = "Remuneratorio"
    tas["F6"] = 0.10
    tas["B7"] = d(2024, 7, 1); tas["C7"] = d(2024, 12, 31); tas["D7"] = "Remuneratorio"
    tas["I7"] = 0.12
    pag = wb["PAGOS"]
    pag["B6"] = d(2024, 3, 1); pag["C6"] = 500000
    pag["B7"] = d(2024, 9, 15); pag["C7"] = 2000000


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    salida = sys.argv[1]
    prueba = "--prueba" in sys.argv
    print(build(salida, prueba=prueba))
