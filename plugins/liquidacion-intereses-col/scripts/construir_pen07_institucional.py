#!/usr/bin/env python3
"""Construye ALIADO_PEN07_IndemnizacionSustitutiva_v1.0.xlsx (sin macros).

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

Versión institucional de la plantilla P6 (indemnización sustitutiva de la pensión de vejez) que
corrige los riesgos 1 a 3 de casos/auditoria_P6_indemnizacion_sustitutiva.md:

  1. Fórmula de días. P6 armaba la fecha como texto y usaba DAYS() dentro de IFERROR(...; 0): un
     error se convertía en 0 días sin aviso. Aquí la fecha se arma con DATE(año; mes; día), se
     comprueba que YEAR, MONTH y DAY devuelvan los mismos valores (rechaza 31 de abril, mes 13,
     texto) y los días son fin − inicio + 1. Ningún error se convierte en cero: la fila queda en
     ERROR y el resultado, BLOQUEADO.
  2. Validación de meses. P6 buscaba el porcentaje y el índice con la etiqueta de texto
     "AAAA-MM" en búsqueda ordenada: "2012-6" podía casar con otro mes. Aquí año, mes y día
     tienen validación de datos (enteros; mes 1 a 12; día 1 a 31) y la búsqueda es exacta
     (MATCH(...; 0)) contra la fecha del primer día del mes.
  3. Periodos sin porcentaje (en P6, los anteriores a 1967). Decreto 1730 de 2001, art. 3: SC y
     PPC se calculan sobre las semanas efectivamente cotizadas y los porcentajes sobre los que se
     cotizó; art. 2: se cuenta la totalidad de las semanas, aun las anteriores a la Ley 100. Un
     periodo sin porcentaje no se cuenta con 0 % ni se descarta en silencio: bloquea el cálculo
     hasta que se cargue el porcentaje certificado en la BASE DE DATOS o se excluya el periodo
     con motivo escrito, que el INFORME relaciona.

Pendientes que esta versión no resuelve (ver la auditoría): mes de indexación (riesgo 4), notas
normativas de P6 (5), porcentajes manuales del régimen subsidiado (6), controles de edad y
declaración (7) y la serie de porcentajes de cotización, que no está verificada en el proyecto y
se carga por el usuario.

Referencia en Python: calculos_pensionales.indemnizacion_sustitutiva_periodos.
Uso: python3 construir_pen07_institucional.py <carpeta_salida>
"""
import csv
import datetime as dt
import os
import sys

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

INSTITUCION = "ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S."
CODIGO = "ALIADO_PEN07_IndemnizacionSustitutiva"
VERSION = "1.0"
FECHA = dt.date(2026, 12, 10)
AZUL = "1F3864"
FILL_IN = PatternFill("solid", fgColor="FFF2CC")
FILL_AUTO = PatternFill("solid", fgColor="E7E6E6")
FILL_PEND = PatternFill("solid", fgColor="F8CBAD")
FILL_HDR = PatternFill("solid", fgColor=AZUL)
OK_FILL = PatternFill("solid", fgColor="C6EFCE")
ERR_FILL = PatternFill("solid", fgColor="FFC7CE")

DIR = os.path.dirname(os.path.abspath(__file__))
SERIE_IPC = os.path.join(DIR, "..", "datos", "ipc_dane_2003_2026.csv")
PRIMER_MES = (1950, 1)
ULTIMO_MES = (2026, 12)
N_FILAS = 40
FILA0 = 8           # primera fila de periodos en DATOS DE ENTRADA y en MOTOR
ENT = "'2 DATOS DE ENTRADA'!"
BASE = "'4 BASE DE DATOS'!"
MOT = "'5 MOTOR DE CÁLCULO'!"


def _hdr(ws, fila, cols):
    for j, c in enumerate(cols, start=1):
        cell = ws.cell(fila, j, c)
        cell.fill = FILL_HDR
        cell.font = Font(bold=True, color="FFFFFF")
        cell.alignment = Alignment(wrap_text=True, vertical="center")


def _meses():
    a, m = PRIMER_MES
    while (a, m) <= ULTIMO_MES:
        yield a, m
        a, m = (a + 1, 1) if m == 12 else (a, m + 1)


def cargar_ipc():
    ipc = {}
    with open(SERIE_IPC, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            ipc[(int(r["anio"]), int(r["mes_num"]))] = float(r["ipc_total"])
    return ipc


def construir(ruta, ipc, porcentajes=None, periodos=None, fecha_reclamacion=None, expediente="EXP-EJEMPLO-001"):
    """porcentajes y periodos solo se usan para libros de prueba; la plantilla se entrega vacía."""
    porcentajes = porcentajes or {}
    periodos = periodos or []
    wb = Workbook()
    wb.remove(wb.active)

    # 0 PORTADA
    ws = wb.create_sheet("0 PORTADA")
    ws["A1"] = INSTITUCION
    ws["A1"].font = Font(bold=True, size=13, color=AZUL)
    ws["A2"] = "Indemnización sustitutiva de la pensión de vejez (Ley 100 de 1993, art. 37; Decreto 1730 de 2001, art. 3)"
    ws["A2"].font = Font(bold=True, size=12)
    for i, (k, v) in enumerate([
        ("Código institucional", CODIGO), ("Versión", VERSION),
        ("Fecha de última actualización", FECHA.isoformat()),
        ("Fecha de última verificación normativa", "2026-12-10: Decreto 1730 de 2001, arts. 2 y 3 (Gestor Normativo). Ver FUENTES OFICIALES."),
        ("Estado operativo", "PENDIENTE_VERIFICACION (serie de porcentajes y riesgos 4 a 7 de la auditoría)"),
        ("Descripción", "I = SBC × SC × PPC. Fechas con DATE() y control de existencia; búsqueda exacta por mes; bloqueo ante periodos sin porcentaje."),
    ], start=4):
        ws.cell(i, 1, k).font = Font(bold=True)
        ws.cell(i, 2, v)
    ws.column_dimensions["A"].width = 40
    ws.column_dimensions["B"].width = 110

    # 1 MANUAL
    man = wb.create_sheet("1 MANUAL DE USO")
    lineas = [
        ("Finalidad", "Liquidar la indemnización sustitutiva de la pensión de vejez con la fórmula del Decreto 1730 de 2001, art. 3: I = SBC × SC × PPC."),
        ("Paso 1", "En DATOS DE ENTRADA, escriba el expediente y la fecha de reclamación (fecha real, no texto)."),
        ("Paso 2", "Por periodo, escriba año, mes y día de inicio y de fin como NÚMEROS (mes 6, no \"06\" ni \"junio\"), y el salario mensual. La validación de datos rechaza texto, meses fuera de 1 a 12 y días fuera de 1 a 31."),
        ("Paso 3", "En BASE DE DATOS, cargue para cada mes el índice de actualización y el porcentaje de cotización para vejez, invalidez y muerte certificado por la administradora. El IPC del DANE 2003-2026 viene cargado; los demás meses están vacíos a propósito."),
        ("Paso 4", "Si un periodo no tiene porcentaje (p. ej. anterior a 1967) y no hay certificación, márquelo EXCLUIR = SI y escriba el motivo. Sin motivo, la fila queda en ERROR."),
        ("Paso 5", "Revise CONTROL DE CALIDAD y la columna ESTADO del MOTOR. Con cualquier ERROR, el valor aparece como BLOQUEADO: no hay ceros silenciosos."),
        ("Metodología", "Días = fin − inicio + 1. Semanas = días / 7 (Ley 797 de 2003, art. 9). Salario indexado = salario × índice del mes de reclamación / índice del mes final del periodo. SBC = Σ(semanas × salario indexado) / Σ semanas / 30 × 7. PPC = Σ(semanas × porcentaje del mes final) / Σ semanas. El porcentaje debe existir también para el mes inicial."),
        ("Advertencia", "Convención del mes de indexación (final del periodo) tomada de P6: PENDIENTE de decisión (riesgo 4 de la auditoría)."),
        ("Advertencia", "Decreto 1730 de 2001, art. 3, inciso 5: si antes de la Ley 100 la administradora no separaba vejez y salud, se toma el 45,45 % de la cotización total. Este ajuste no está automatizado: el porcentaje que se cargue en la base debe venir ya ajustado y con su soporte."),
        ("Advertencia", "No modela la edad ni la declaración de imposibilidad de seguir cotizando (Decreto 1730 de 2001, art. 4): PENDIENTE (riesgo 7)."),
        ("Advertencia", "No sustituye la revisión del abogado responsable. Ningún resultado queda aprobado sin su revisión."),
    ]
    man["A1"] = "Manual de uso"
    man["A1"].font = Font(bold=True, size=12)
    for i, (t, txt) in enumerate(lineas, start=3):
        man.cell(i, 1, t).font = Font(bold=True, color="C00000" if t == "Advertencia" else "000000")
        man.cell(i, 2, txt).alignment = Alignment(wrap_text=True, vertical="top")
    man.column_dimensions["A"].width = 16
    man.column_dimensions["B"].width = 130

    # 2 DATOS DE ENTRADA
    e = wb.create_sheet("2 DATOS DE ENTRADA")
    e["A1"] = "Datos de entrada (celdas amarillas)"
    e["A1"].font = Font(bold=True)
    e["A3"], e["B3"] = "ID de expediente", expediente
    e["A4"], e["B4"] = "Fecha de reclamación", fecha_reclamacion
    e["B4"].number_format = "yyyy-mm-dd"
    for c in ("B3", "B4"):
        e[c].fill = FILL_IN
    _hdr(e, FILA0 - 1, ["N.º", "Año inicio", "Mes inicio", "Día inicio", "Año fin", "Mes fin", "Día fin",
                         "Salario mensual (pesos)", "Excluir (SI)", "Motivo de exclusión"])
    ult = FILA0 + N_FILAS - 1
    for i in range(N_FILAS):
        r = FILA0 + i
        e.cell(r, 1, i + 1)
        if i < len(periodos):
            p = periodos[i]
            for j, v in enumerate(p[:7], start=2):
                e.cell(r, j, v)
            if len(p) > 7:
                e.cell(r, 9, "SI")
                e.cell(r, 10, p[7])
        e.cell(r, 8).number_format = "#,##0"
        for j in range(2, 11):
            e.cell(r, j).fill = FILL_IN
    validaciones = [
        (DataValidation(type="whole", operator="between", formula1="1900", formula2="2100", showErrorMessage=True,
                        errorTitle="Año inválido", error="Escriba el año como número entero entre 1900 y 2100."),
         [f"B{FILA0}:B{ult}", f"E{FILA0}:E{ult}"]),
        (DataValidation(type="whole", operator="between", formula1="1", formula2="12", showErrorMessage=True,
                        errorTitle="Mes inválido", error="Escriba el mes como número entero de 1 a 12 (no texto)."),
         [f"C{FILA0}:C{ult}", f"F{FILA0}:F{ult}"]),
        (DataValidation(type="whole", operator="between", formula1="1", formula2="31", showErrorMessage=True,
                        errorTitle="Día inválido", error="Escriba el día como número entero de 1 a 31."),
         [f"D{FILA0}:D{ult}", f"G{FILA0}:G{ult}"]),
        (DataValidation(type="decimal", operator="greaterThan", formula1="0", showErrorMessage=True,
                        errorTitle="Salario inválido", error="El salario debe ser un número mayor que cero."),
         [f"H{FILA0}:H{ult}"]),
        (DataValidation(type="list", formula1='"SI"', allow_blank=True, showErrorMessage=True,
                        errorTitle="Exclusión", error="Escriba SI o deje la celda vacía."),
         [f"I{FILA0}:I{ult}"]),
        (DataValidation(type="date", operator="greaterThan", formula1="1", showErrorMessage=True,
                        errorTitle="Fecha inválida", error="Escriba una fecha válida."),
         ["B4"]),
    ]
    for dv, rangos in validaciones:
        e.add_data_validation(dv)
        for rg in rangos:
            dv.add(rg)
    for col, w in zip("ABCDEFGHIJ", [6, 11, 11, 11, 11, 11, 11, 22, 12, 50]):
        e.column_dimensions[col].width = w
    e.column_dimensions["A"].width = 26

    # 3 PARÁMETROS
    p = wb.create_sheet("3 PARÁMETROS NORMATIVOS")
    _hdr(p, 1, ["Parámetro", "Valor", "Fuente", "Estado"])
    p.append(["Días por semana", 7, "Ley 797 de 2003, art. 9 (semana = 7 días calendario)", "VERIFICADO (casos/fuentes_verificadas.md, ítem 22)"])
    p.append(["Días por mes para el SBC", 30, "Estructura de cálculo de P6", "PENDIENTE de fuente normativa"])
    p.append(["Proporción vejez sin separación de salud", 0.4545, "Decreto 1730 de 2001, art. 3, inciso 5", "VERIFICADO; no automatizado"])
    p.append(["Primer mes de la serie de porcentajes en P6", dt.date(1967, 1, 1), "Dato de la plantilla P6", "Dato, no regla normativa"])
    p["B5"].number_format = "yyyy-mm"
    p["D3"].fill = FILL_PEND
    for col, w in zip("ABCD", [42, 14, 60, 50]):
        p.column_dimensions[col].width = w

    # 4 BASE DE DATOS
    b = wb.create_sheet("4 BASE DE DATOS")
    _hdr(b, 1, ["Mes (día 1)", "Índice de actualización", "Porcentaje de cotización IVM (puntos, 16 = 16 %)", "Fuente del porcentaje"])
    n_base = 1
    for n_base, (a, m) in enumerate(_meses(), start=2):
        b.cell(n_base, 1, dt.date(a, m, 1)).number_format = "yyyy-mm"
        if (a, m) in ipc:
            b.cell(n_base, 2, ipc[(a, m)])
        else:
            b.cell(n_base, 2).fill = FILL_IN
        if (a, m) in porcentajes:
            b.cell(n_base, 3, porcentajes[(a, m)])
        b.cell(n_base, 3).fill = FILL_IN
        b.cell(n_base, 4).fill = FILL_IN
    for col, w in zip("ABCD", [14, 22, 30, 50]):
        b.column_dimensions[col].width = w
    rb_a, rb_b, rb_c = (f"{BASE}$A$2:$A${n_base}", f"{BASE}$B$2:$B${n_base}", f"{BASE}$C$2:$C${n_base}")

    # 5 MOTOR
    mo = wb.create_sheet("5 MOTOR DE CÁLCULO")
    _hdr(mo, FILA0 - 1, ["Inicio", "Fin", "Fechas válidas", "Excluido", "Días", "% mes inicial", "% mes final",
                          "Índice mes final", "Semanas", "ESTADO", "Salario indexado", "Semanas × salario",
                          "Semanas × %", "Semanas liquidadas", "Error (1/0)"])
    mo["A1"] = "Índice del mes de reclamación"
    mo["C1"] = (f"=IF(ISNUMBER({ENT}$B$4),IFERROR(INDEX({rb_b},MATCH(DATE(YEAR({ENT}$B$4),MONTH({ENT}$B$4),1),{rb_a},0)),\"\"),\"\")")
    recl = f"{ENT}$B$4"
    for i in range(N_FILAS):
        r = FILA0 + i
        s = lambda col: f"{ENT}{col}{r}"
        vacia = f"COUNTA({s('B')}:{s('J')})=0"
        mo.cell(r, 1, f"=IF(COUNT({s('B')}:{s('D')})=3,DATE({s('B')},{s('C')},{s('D')}),\"\")")
        mo.cell(r, 2, f"=IF(COUNT({s('E')}:{s('G')})=3,DATE({s('E')},{s('F')},{s('G')}),\"\")")
        mo.cell(r, 3, (f"=IF({vacia},\"\",IF(AND(ISNUMBER(A{r}),ISNUMBER(B{r})),"
                        f"IF(AND({s('C')}=INT({s('C')}),{s('F')}=INT({s('F')}),{s('D')}=INT({s('D')}),{s('G')}=INT({s('G')}),"
                        f"{s('C')}>=1,{s('C')}<=12,{s('F')}>=1,{s('F')}<=12,"
                        f"YEAR(A{r})={s('B')},MONTH(A{r})={s('C')},DAY(A{r})={s('D')},"
                        f"YEAR(B{r})={s('E')},MONTH(B{r})={s('F')},DAY(B{r})={s('G')}),\"OK\",\"ERROR\"),\"ERROR\"))"))
        mo.cell(r, 4, f"=IF(TRIM({s('I')})=\"SI\",1,0)")
        mo.cell(r, 5, f"=IF(C{r}=\"OK\",MAX(0,B{r}-A{r}+1),0)")
        mo.cell(r, 6, f"=IF(C{r}=\"OK\",IFERROR(INDEX({rb_c},MATCH(DATE(YEAR(A{r}),MONTH(A{r}),1),{rb_a},0)),\"\"),\"\")")
        mo.cell(r, 7, f"=IF(C{r}=\"OK\",IFERROR(INDEX({rb_c},MATCH(DATE(YEAR(B{r}),MONTH(B{r}),1),{rb_a},0)),\"\"),\"\")")
        mo.cell(r, 8, f"=IF(C{r}=\"OK\",IFERROR(INDEX({rb_b},MATCH(DATE(YEAR(B{r}),MONTH(B{r}),1),{rb_a},0)),\"\"),\"\")")
        mo.cell(r, 9, f"=E{r}/'3 PARÁMETROS NORMATIVOS'!$B$2")
        mo.cell(r, 10, (f"=IF({vacia},\"\",IF(D{r}=1,IF(C{r}<>\"OK\",\"ERROR: fecha inválida\","
                         f"IF(LEN(TRIM({s('J')}))>0,\"EXCLUIDO\",\"ERROR: exclusión sin motivo\")),"
                         f"IF(C{r}<>\"OK\",\"ERROR: fecha inválida o mes no numérico\","
                         f"IF(B{r}<A{r},\"ERROR: fin anterior al inicio\","
                         f"IF(B{r}>{recl},\"ERROR: fin posterior a la reclamación\","
                         f"IF(NOT(N({s('H')})>0),\"ERROR: salario\","
                         f"IF(OR(NOT(N(F{r})>0),NOT(N(G{r})>0)),\"ERROR: sin porcentaje de cotización\"&IF(A{r}<DATE(1967,1,1),\" (anterior a 1967)\",\"\"),"
                         f"IF(N(G{r})>100,\"ERROR: porcentaje mayor que 100\","
                         f"IF(NOT(N(H{r})>0),\"ERROR: sin índice del mes final\",\"OK\")))))))))"))
        mo.cell(r, 11, f"=IF(AND(J{r}=\"OK\",ISNUMBER($C$1)),{s('H')}*$C$1/H{r},0)")
        mo.cell(r, 12, f"=IF(J{r}=\"OK\",I{r}*K{r},0)")
        mo.cell(r, 13, f"=IF(J{r}=\"OK\",I{r}*G{r},0)")
        mo.cell(r, 14, f"=IF(J{r}=\"OK\",I{r},0)")
        mo.cell(r, 15, f"=IF(LEFT(J{r},5)=\"ERROR\",1,0)")
        mo.cell(r, 1).number_format = "yyyy-mm-dd"
        mo.cell(r, 2).number_format = "yyyy-mm-dd"
        for j in range(1, 16):
            mo.cell(r, j).fill = FILL_AUTO
    for col, w in zip("ABCDEFGHIJKLMNO", [12, 12, 10, 9, 8, 10, 10, 12, 10, 46, 16, 18, 12, 12, 8]):
        mo.column_dimensions[col].width = w
    mo.conditional_formatting.add(f"J{FILA0}:J{ult}", CellIsRule(operator="equal", formula=['"OK"'], fill=OK_FILL))
    mo.protection.sheet = True

    # 6 RESULTADOS
    rg = lambda col: f"{MOT}{col}{FILA0}:{col}{ult}"
    res = wb.create_sheet("6 RESULTADOS")
    res["A1"] = "Resultados"
    res["A1"].font = Font(bold=True)
    filas_res = [
        ("Filas con error", f"=SUM({rg('O')})"),
        ("Periodos liquidados", f"=COUNTIF({rg('J')},\"OK\")"),
        ("Periodos excluidos con motivo", f"=COUNTIF({rg('J')},\"EXCLUIDO\")"),
        ("Días liquidados", f"=SUMPRODUCT(({rg('J')}=\"OK\")*{rg('E')})"),
        ("Semanas cotizadas (SC)", f"=SUM({rg('N')})"),
        ("Salario base semanal (SBC)", f"=IF(B7>0,SUM({rg('L')})/B7/'3 PARÁMETROS NORMATIVOS'!$B$3*'3 PARÁMETROS NORMATIVOS'!$B$2,0)"),
        ("Promedio ponderado de porcentajes (PPC, %)", f"=IF(B7>0,SUM({rg('M')})/B7,0)"),
        ("Estado", f"=IF(AND(B3=0,B4>0,ISNUMBER({MOT}$C$1)),\"OK\",\"BLOQUEADO\")"),
        ("Indemnización sustitutiva (pesos)", "=IF(B10=\"OK\",ROUND(B8*B7*B9/100,2),\"BLOQUEADO\")"),
    ]
    for i, (k, f) in enumerate(filas_res, start=3):
        res.cell(i, 1, k)
        res.cell(i, 2, f).fill = FILL_AUTO
    res["B11"].number_format = "#,##0.00"
    res.conditional_formatting.add("B10", CellIsRule(operator="equal", formula=['"BLOQUEADO"'], fill=ERR_FILL))
    res.column_dimensions["A"].width = 44
    res.column_dimensions["B"].width = 24
    res.protection.sheet = True

    # 7 INFORME
    inf = wb.create_sheet("7 INFORME")
    inf["A1"] = ("=\"Expediente \"&'2 DATOS DE ENTRADA'!B3&\": \"&IF('6 RESULTADOS'!B10=\"OK\","
                 "\"indemnización sustitutiva de $\"&TEXT('6 RESULTADOS'!B11,\"#,##0.00\")&\" por \"&TEXT('6 RESULTADOS'!B7,\"0.00\")&\" semanas.\","
                 "\"cálculo BLOQUEADO por \"&'6 RESULTADOS'!B3&\" fila(s) con error. Revise la columna ESTADO del motor.\")")
    inf["A3"] = "Periodos excluidos con motivo (art. 2 del Decreto 1730 de 2001 exige contar todas las semanas cotizadas: la exclusión debe estar soportada)"
    inf["A3"].font = Font(bold=True)
    for i in range(N_FILAS):
        r = FILA0 + i
        inf.cell(4 + i, 1, f"=IF({MOT}J{r}=\"EXCLUIDO\",\"Periodo \"&{ENT}A{r}&\": \"&{ENT}J{r},\"\")")
    inf.column_dimensions["A"].width = 130

    # 8 FUENTES
    fu = wb.create_sheet("8 FUENTES OFICIALES")
    _hdr(fu, 1, ["Norma o fuente", "Contenido usado", "Estado de verificación", "Fuente consultada"])
    for f in [
        ("Ley 100 de 1993, art. 37", "Derecho a la indemnización sustitutiva: SBC promedio semanal × semanas × promedio ponderado de porcentajes", "Verificado en texto (casos/fuentes_verificadas.md, ítem 21); vigencia PENDIENTE", "secretariasenado.gov.co/senado/basedoc/ley_0100_1993.html"),
        ("Decreto 1730 de 2001, art. 2, inciso 4", "Se cuenta la totalidad de las semanas cotizadas, aun las anteriores a la Ley 100", "Verificado en texto, consulta 2026-12-10", "funcionpublica.gov.co/eva/gestornormativo/norma.php?i=6186"),
        ("Decreto 1730 de 2001, art. 3", "I = SBC × SC × PPC; definición de SBC, SC y PPC; regla del 45,45 %", "Verificado en texto, consulta 2026-12-10. Art. 1 modificado por el Decreto 4640 de 2005 (no usado aquí)", "funcionpublica.gov.co/eva/gestornormativo/norma.php?i=6186"),
        ("Ley 797 de 2003, art. 9", "Semana = 7 días calendario", "Verificado (ítem 22)", "secretariasenado.gov.co"),
        ("DANE, IPC serie de empalme 2003-2026", "Índice de actualización", "Archivo del repositorio", "datos/ipc_dane_2003_2026.csv"),
        ("Serie de porcentajes de cotización IVM", "Porcentaje por mes", "NO VERIFICADA: la carga el usuario con certificación de la administradora", "—"),
    ]:
        fu.append(list(f))
    for col, w in zip("ABCD", [36, 70, 50, 56]):
        fu.column_dimensions[col].width = w

    # 9 CONTROL
    c = wb.create_sheet("9 CONTROL DE CALIDAD")
    _hdr(c, 2, ["Control", "Descripción", "Resultado"])
    ctrl = [
        ("C1 Fecha de reclamación", "Es una fecha y tiene índice en la base", f"=IF(ISNUMBER({MOT}$C$1),\"OK\",\"ERROR\")"),
        ("C2 Fechas de periodos (riesgos 1 y 2)", "Cada fila diligenciada arma fechas reales con DATE() y meses numéricos de 1 a 12", f"=IF(COUNTIF({rg('C')},\"ERROR\")=0,\"OK\",\"ERROR\")"),
        ("C3 Días mayores que cero (riesgo 1)", "Ningún periodo liquidado tiene 0 días", f"=IF(SUMPRODUCT(({rg('J')}=\"OK\")*({rg('E')}<=0))=0,\"OK\",\"ERROR\")"),
        ("C4 Porcentaje en mes inicial y final (riesgo 3)", "Ningún periodo no excluido carece de porcentaje", f"=IF(SUMPRODUCT(--(LEFT({rg('J')},21)=\"ERROR: sin porcentaje\"))=0,\"OK\",\"ERROR\")"),
        ("C5 Exclusiones motivadas", "Toda exclusión tiene motivo escrito", f"=IF(SUMPRODUCT(--({rg('J')}=\"ERROR: exclusión sin motivo\"))=0,\"OK\",\"ERROR\")"),
        ("C6 Sin errores", "Ninguna fila en ERROR", "=IF('6 RESULTADOS'!B3=0,\"OK\",\"ERROR\")"),
    ]
    for i, (a, d, f) in enumerate(ctrl, start=3):
        c.cell(i, 1, a)
        c.cell(i, 2, d)
        c.cell(i, 3, f)
    c.conditional_formatting.add("C3:C8", CellIsRule(operator="equal", formula=['"OK"'], fill=OK_FILL))
    c.conditional_formatting.add("C3:C8", CellIsRule(operator="equal", formula=['"ERROR"'], fill=ERR_FILL))
    for col, w in zip("ABC", [44, 70, 12]):
        c.column_dimensions[col].width = w

    # 10 HISTORIAL
    h = wb.create_sheet("10 HISTORIAL")
    _hdr(h, 1, ["Versión", "Fecha", "Cambio", "Responsable"])
    h.append([VERSION, FECHA.isoformat(),
              "Corrige riesgos 1 a 3 de la auditoría de P6: DATE() con control de existencia en lugar de DAYS() con texto; "
              "validación de meses y búsqueda exacta; bloqueo de periodos sin porcentaje (anteriores a 1967) con exclusión motivada.",
              INSTITUCION])
    for col, w in zip("ABCD", [10, 14, 110, 40]):
        h.column_dimensions[col].width = w

    wb.save(ruta)
    return ruta


def main(carpeta):
    os.makedirs(carpeta, exist_ok=True)
    ruta = os.path.join(carpeta, f"{CODIGO}_v{VERSION}.xlsx")
    construir(ruta, cargar_ipc())
    print(ruta)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(DIR, "..", "biblioteca", "plantillas"))
