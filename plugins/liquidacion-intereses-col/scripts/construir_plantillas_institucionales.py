#!/usr/bin/env python3
"""Construye las plantillas institucionales ALIADO con fórmulas, sin macros.

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

Plantillas construidas en esta versión (las de fórmula verificada):
  ALIADO_PEN09_TasaReemplazoLey797_v1.0.xlsx
  ALIADO_PEN04_IBL10Anios_v1.0.xlsx

Estructura (hojas): 0 PORTADA, 1 MANUAL DE USO, 2 DATOS DE ENTRADA, 3 PARÁMETROS NORMATIVOS,
4 BASE DE DATOS, 5 MOTOR DE CÁLCULO, 6 RESULTADOS, 7 INFORME, 8 FUENTES OFICIALES,
9 CONTROL DE CALIDAD, 10 HISTORIAL DE ACTUALIZACIONES.

Convención de celdas: amarillo = editable; gris = fórmula automática (hoja protegida sin
contraseña); rojo/verde en CONTROL = error/OK. Parámetros no verificados llevan "PENDIENTE".

Uso: python3 construir_plantillas_institucionales.py <carpeta_salida>
"""
import datetime as dt
import os
import sys
from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

INSTITUCION = "ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S."
FECHA_CORTE = dt.date(2026, 12, 2)
AZUL = "1F3864"
FILL_IN = PatternFill("solid", fgColor="FFF2CC")
FILL_AUTO = PatternFill("solid", fgColor="E7E6E6")
FILL_PEND = PatternFill("solid", fgColor="F8CBAD")
FILL_HDR = PatternFill("solid", fgColor=AZUL)
FONT_HDR = Font(bold=True, color="FFFFFF")
OK_FILL = PatternFill("solid", fgColor="C6EFCE")
ERR_FILL = PatternFill("solid", fgColor="FFC7CE")


def _hoja_portada(wb, codigo, titulo, estado, descripcion):
    ws = wb.create_sheet("0 PORTADA")
    ws["A1"] = INSTITUCION
    ws["A1"].font = Font(bold=True, size=13, color=AZUL)
    ws["A2"] = titulo
    ws["A2"].font = Font(bold=True, size=12)
    filas = [
        ("Código institucional", codigo),
        ("Versión", "1.0"),
        ("Fecha de última actualización", FECHA_CORTE.isoformat()),
        ("Fecha de última verificación normativa", "2026-12-02 (parcial, ver FUENTES OFICIALES)"),
        ("Estado operativo", estado),
        ("Descripción", descripcion),
    ]
    for i, (k, v) in enumerate(filas, start=4):
        ws.cell(i, 1, k).font = Font(bold=True)
        ws.cell(i, 2, v)
    ws.column_dimensions["A"].width = 40
    ws.column_dimensions["B"].width = 95
    return ws


def _encabezado(ws, fila, columnas):
    for j, c in enumerate(columnas, start=1):
        cell = ws.cell(fila, j, c)
        cell.fill = FILL_HDR
        cell.font = FONT_HDR
        cell.alignment = Alignment(wrap_text=True, vertical="center")


def _hoja_manual(wb, pasos, advertencias):
    ws = wb.create_sheet("1 MANUAL DE USO")
    ws["A1"] = "Manual de uso"
    ws["A1"].font = Font(bold=True, size=12)
    r = 3
    for titulo, lineas in pasos:
        ws.cell(r, 1, titulo).font = Font(bold=True)
        r += 1
        for linea in lineas:
            ws.cell(r, 1, linea).alignment = Alignment(wrap_text=True)
            r += 1
        r += 1
    ws.cell(r, 1, "Advertencias profesionales").font = Font(bold=True, color="C00000")
    r += 1
    for a in advertencias:
        ws.cell(r, 1, a).alignment = Alignment(wrap_text=True)
        r += 1
    ws.column_dimensions["A"].width = 130
    return ws


def _hoja_fuentes(wb, filas):
    ws = wb.create_sheet("8 FUENTES OFICIALES")
    _encabezado(ws, 1, ["Norma o fuente", "Contenido usado", "Estado de verificación", "Fuente consultada"])
    for i, f in enumerate(filas, start=2):
        for j, v in enumerate(f, start=1):
            ws.cell(i, j, v).alignment = Alignment(wrap_text=True, vertical="top")
    for col, ancho in zip("ABCD", [42, 70, 34, 60]):
        ws.column_dimensions[col].width = ancho
    return ws


def _hoja_historial(wb):
    ws = wb.create_sheet("10 HISTORIAL")
    _encabezado(ws, 1, ["Versión", "Fecha", "Cambio", "Responsable"])
    ws.append(["1.0", FECHA_CORTE.isoformat(),
               "Construcción inicial con fórmulas; controles y pruebas contra libro de referencia en Python.",
               "ALIADO – equipo de automatización"])
    for col, ancho in zip("ABCD", [10, 14, 90, 30]):
        ws.column_dimensions[col].width = ancho


def _formato_controles(ws, rango):
    ws.conditional_formatting.add(rango, CellIsRule(operator="equal", formula=['"OK"'], fill=OK_FILL))
    ws.conditional_formatting.add(rango, CellIsRule(operator="equal", formula=['"ERROR"'], fill=ERR_FILL))


# ---------------------------------------------------------------- P9
def construir_p9(ruta):
    wb = Workbook()
    wb.remove(wb.active)
    _hoja_portada(wb, "ALIADO_PEN09_TasaReemplazoLey797", "Tasa de reemplazo — Ley 797 de 2003 (artículo 10)",
                  "PENDIENTE_ACTUALIZACION",
                  "Calcula la tasa de reemplazo y la mesada inicial con r = 65,5 − 0,5 s, incremento de 1,5 % por cada 50 semanas sobre el mínimo, tope de 80 %.")
    _hoja_manual(wb,
        [("Finalidad", ["Obtener la tasa de reemplazo y la mesada inicial de una pensión de vejez según la Ley 797 de 2003, art. 10."]),
         ("Casos de uso", ["Liquidación de mesada inicial con IBL y semanas cotizadas conocidas.", "Verificación de una mesada reconocida por una entidad."]),
         ("Requisitos previos", ["IBL en pesos (IBL actualizado con IPC, Ley 100 de 1993, art. 21; usar P3 cuando sea necesario).", "Salario mínimo legal mensual vigente del año de causación (ver PARÁMETROS).", "Semanas cotizadas al sistema."]),
         ("Pasos", ["1. Diligencie en DATOS DE ENTRADA las celdas amarillas: ID de expediente, ID de cliente, IBL, SMLMV, semanas, fecha de reconocimiento.",
                    "2. Revise el CONTROL DE CALIDAD: todas las filas deben decir OK.",
                    "3. Lea RESULTADOS y el INFORME. No copie cifras sin revisar el control.",
                    "4. Para un nuevo asunto, copie el libro desde la biblioteca y no reutilice un libro con datos de otro expediente."]),
         ("Metodología", ["s = IBL / SMLMV.  Base = 65,5 − 0,5 × s.  Bloques = entero(max(0, semanas − semanas mínimas) / 50).  Tasa = mín(80; máx(0; Base + 1,5 × Bloques)).  Mesada = IBL × Tasa / 100; si es inferior al SMLMV se aplica el SMLMV."]),
        ],
        ["Umbral de aplicación de r = 65,5 − 0,5 s: PENDIENTE de texto completo del art. 10 Ley 797. Use el resultado con esta advertencia.",
         "Semanas mínimas (1.300): PENDIENTE de verificación del art. 9 Ley 797.",
         "No se aplica a régimen de transición ni a regímenes especiales sin revisión jurídica.",
         "Este cálculo es una herramienta de apoyo; no sustituye la verificación del abogado responsable."])

    p = wb.create_sheet("3 PARÁMETROS NORMATIVOS")
    _encabezado(p, 1, ["Parámetro", "Valor", "Fuente", "Estado"])
    filas_p = [
        ("Base (%)", 65.5, "Ley 797 de 2003, art. 10", "VERIFICADO en extracto"),
        ("Pendiente por s", 0.5, "Ley 797 de 2003, art. 10 (r = 65,50 − 0,50 s)", "VERIFICADO en extracto; umbral PENDIENTE"),
        ("Semanas mínimas", 1300, "Ley 797 de 2003, art. 9 (no leído)", "PENDIENTE"),
        ("Semanas por bloque", 50, "Ley 797 de 2003, art. 10", "VERIFICADO (C-083/19)"),
        ("Incremento por bloque (%)", 1.5, "Ley 797 de 2003, art. 10", "VERIFICADO (C-083/19)"),
        ("Tope de tasa (%)", 80, "Ley 797 de 2003, art. 10", "VERIFICADO"),
    ]
    for i, f in enumerate(filas_p, start=2):
        for j, v in enumerate(f, start=1):
            c = p.cell(i, j, v)
            if j == 4 and "PENDIENTE" in str(v):
                c.fill = FILL_PEND
    for col, ancho in zip("ABCD", [28, 12, 52, 44]):
        p.column_dimensions[col].width = ancho
    p["A10"] = "Salario mínimo por año: ingrese el valor vigente en DATOS DE ENTRADA. Año 2026: Decreto 0159 de 2026 (transitorio), valor pendiente de texto oficial."

    e = wb.create_sheet("2 DATOS DE ENTRADA")
    e["A1"] = "Datos de entrada (celdas amarillas)"
    e["A1"].font = Font(bold=True)
    campos = [
        ("ID de expediente", "EXP-EJEMPLO-001", None),
        ("ID de cliente", "CLI-EJEMPLO-001", None),
        ("IBL (pesos)", 3000000, "IBL"),
        ("SMLMV del año de causación (pesos)", 1300000, "SMLMV"),
        ("Semanas cotizadas", 1500, "SEM"),
        ("Fecha de reconocimiento", FECHA_CORTE, None),
    ]
    for i, (nombre, valor, _) in enumerate(campos, start=3):
        e.cell(i, 1, nombre)
        c = e.cell(i, 2, valor)
        c.fill = FILL_IN
    e["B8"].number_format = "yyyy-mm-dd"
    e.column_dimensions["A"].width = 40
    e.column_dimensions["B"].width = 26
    dv_num = DataValidation(type="decimal", operator="greaterThanOrEqual", formula1="0", allow_blank=False)
    dv_num.error = "Ingrese un número no negativo"
    e.add_data_validation(dv_num)
    dv_num.add("B5")
    dv_num.add("B6")
    dv_sem = DataValidation(type="whole", operator="between", formula1="0", formula2="2000")
    dv_sem.error = "Semanas entre 0 y 2000"
    e.add_data_validation(dv_sem)
    dv_sem.add("B7")
    e["A10"] = "Nota: el SMLMV debe corresponder al año de causación; verifique en PARÁMETROS antes de liquidar."

    m = wb.create_sheet("5 MOTOR DE CÁLCULO")
    m["A1"] = "Motor de cálculo (fórmulas, no editar)"
    m["A1"].font = Font(bold=True)
    formulas = [
        ("s = IBL / SMLMV", "='2 DATOS DE ENTRADA'!B5/'2 DATOS DE ENTRADA'!B6"),
        ("Base = 65,5 − 0,5 s", "='3 PARÁMETROS NORMATIVOS'!B2-'3 PARÁMETROS NORMATIVOS'!B3*B3"),
        ("Semanas sobre el mínimo", "=MAX(0,'2 DATOS DE ENTRADA'!B7-'3 PARÁMETROS NORMATIVOS'!B4)"),
        ("Bloques de 50 semanas", "=INT(B5/'3 PARÁMETROS NORMATIVOS'!B5)"),
        ("Incremento (%)", "=B6*'3 PARÁMETROS NORMATIVOS'!B6"),
        ("Tasa aplicada (%)", "=MIN('3 PARÁMETROS NORMATIVOS'!B7,MAX(0,B4+B7))"),
        ("Mesada sin mínimo", "='2 DATOS DE ENTRADA'!B5*B8/100"),
        ("Mesada con mínimo", "=MAX(B9,'2 DATOS DE ENTRADA'!B6)"),
        ("Cumple semanas mínimas", "=IF('2 DATOS DE ENTRADA'!B7>='3 PARÁMETROS NORMATIVOS'!B4,\"SI\",\"NO\")"),
    ]
    for i, (k, f) in enumerate(formulas, start=3):
        m.cell(i, 1, k)
        c = m.cell(i, 2, f)
        c.fill = FILL_AUTO
    m.column_dimensions["A"].width = 32
    m.column_dimensions["B"].width = 22

    r = wb.create_sheet("6 RESULTADOS")
    r["A1"] = "Resultados"
    r["A1"].font = Font(bold=True)
    res = [
        ("Tasa de reemplazo (%)", "='5 MOTOR DE CÁLCULO'!B8"),
        ("Mesada inicial (pesos)", "='5 MOTOR DE CÁLCULO'!B10"),
        ("Se aplicó el mínimo", "=IF('5 MOTOR DE CÁLCULO'!B10>'5 MOTOR DE CÁLCULO'!B9,\"SI\",\"NO\")"),
        ("Cumple semanas mínimas", "='5 MOTOR DE CÁLCULO'!B11"),
        ("Estado de controles", "=IF(COUNTIF('9 CONTROL DE CALIDAD'!C3:C10,\"ERROR\")=0,\"OK\",\"REVISAR\")"),
    ]
    for i, (k, f) in enumerate(res, start=3):
        r.cell(i, 1, k).font = Font(bold=True)
        r.cell(i, 2, f).fill = FILL_AUTO
    r.column_dimensions["A"].width = 30
    r.column_dimensions["B"].width = 22

    inf = wb.create_sheet("7 INFORME")
    inf["A1"] = "Informe"
    inf["A1"].font = Font(bold=True)
    inf["A3"] = ("=\"Expediente \"&'2 DATOS DE ENTRADA'!B3&\": tasa de reemplazo \"&TEXT('6 RESULTADOS'!B3,\"0.0000\")"
                 "&\" %, mesada inicial $\"&TEXT('6 RESULTADOS'!B4,\"#,##0.00\")&\". Controles: \"&'6 RESULTADOS'!B7&\".\"")
    inf["A5"] = "Advertencia: el umbral de la fórmula y las semanas mínimas están PENDIENTES de verificación en texto oficial."
    inf.column_dimensions["A"].width = 120

    c = wb.create_sheet("9 CONTROL DE CALIDAD")
    _encabezado(c, 2, ["Control", "Descripción", "Resultado"])
    ctrl = [
        ("C1 IBL positivo", "IBL mayor que cero", "=IF('2 DATOS DE ENTRADA'!B5>0,\"OK\",\"ERROR\")"),
        ("C2 SMLMV positivo", "SMLMV mayor que cero", "=IF('2 DATOS DE ENTRADA'!B6>0,\"OK\",\"ERROR\")"),
        ("C3 Semanas no negativas", "Semanas mayores o iguales a cero", "=IF('2 DATOS DE ENTRADA'!B7>=0,\"OK\",\"ERROR\")"),
        ("C4 Tasa dentro de rango", "Entre 0 y el tope", "=IF(AND('5 MOTOR DE CÁLCULO'!B8>=0,'5 MOTOR DE CÁLCULO'!B8<='3 PARÁMETROS NORMATIVOS'!B7),\"OK\",\"ERROR\")"),
        ("C5 Mesada no inferior al mínimo", "Mesada con mínimo igual o superior al SMLMV", "=IF('5 MOTOR DE CÁLCULO'!B10>='2 DATOS DE ENTRADA'!B6,\"OK\",\"ERROR\")"),
        ("C6 Expediente identificado", "ID de expediente no vacío", "=IF(LEN('2 DATOS DE ENTRADA'!B3)>0,\"OK\",\"ERROR\")"),
        ("C7 Cliente identificado", "ID de cliente no vacío", "=IF(LEN('2 DATOS DE ENTRADA'!B4)>0,\"OK\",\"ERROR\")"),
        ("C8 Umbral pendiente", "Advertencia: umbral de la fórmula pendiente", "=\"PENDIENTE\""),
    ]
    for i, (a, b, f) in enumerate(ctrl, start=3):
        c.cell(i, 1, a)
        c.cell(i, 2, b)
        c.cell(i, 3, f)
    _formato_controles(c, "C3:C10")
    c.column_dimensions["A"].width = 34
    c.column_dimensions["B"].width = 52
    c.column_dimensions["C"].width = 14

    _hoja_fuentes(wb, [
        ("Ley 797 de 2003, art. 10", "r = 65,50 − 0,50 s; 1,5 % por cada 50 semanas; tope 80 %", "Verificado en extracto (Gestor Normativo y Senado)", "funcionpublica.gov.co (norma.php?i=7223); secretariasenado.gov.co"),
        ("Corte Constitucional C-083 de 2019", "Confirma 1,5 % por cada 50 semanas adicionales", "Verificado en extracto", "corteconstitucional.gov.co/relatoria/2019/c-083-19"),
        ("Ley 797 de 2003, art. 9", "Semanas mínimas", "PENDIENTE", "No leído"),
        ("Decreto 0159 de 2026", "Salario mínimo 2026 (transitorio)", "Existencia verificada; valor de fuente secundaria", "dapre.presidencia.gov.co"),
    ])
    _hoja_historial(wb)
    wb.save(ruta)


# ---------------------------------------------------------------- P3
def construir_p3(ruta, ipc, periodos):
    wb = Workbook()
    wb.remove(wb.active)
    _hoja_portada(wb, "ALIADO_PEN04_IBL10Anios", "IBL promedio de 10 años actualizado con IPC (Ley 100 de 1993, art. 21)",
                  "PENDIENTE_ACTUALIZACION",
                  "Promedio ponderado por días de los IBC de los últimos 10 años, actualizado con IPC final / IPC del mes de inicio de cada periodo.")
    _hoja_manual(wb,
        [("Finalidad", ["Calcular el IBL de 10 años para pensión de vejez con actualización por IPC (Ley 100 de 1993, art. 21)."]),
         ("Requisitos previos", ["IBC mensual por periodo de cotización (historia laboral).", "IPC del DANE del mes de inicio de cada periodo y del mes de corte (BASE DE DATOS)."]),
         ("Pasos", ["1. Ingrese ID de expediente y fecha de corte en DATOS DE ENTRADA.",
                    "2. Ingrese los periodos (inicio, fin, IBC mensual) en la tabla amarilla. Puede dejar filas vacías.",
                    "3. Verifique CONTROL DE CALIDAD: todas las filas deben decir OK.",
                    "4. Lea RESULTADOS: IBL y días en la ventana."]),
         ("Metodología", ["Ventana = (fecha de corte − 10 años) + 1 día.  Días en ventana = días entre inicio efectivo y fin efectivo (recortados a la ventana y a la fecha de corte).  IBC actualizado = IBC × IPC corte / IPC del mes de inicio.  IBL = Σ(IBC actualizado × días) / Σ días."]),
        ],
        ["La convención de días por periodo y el uso del IPC del mes de inicio siguen la plantilla de referencia; PENDIENTE de verificación con providencia y con el DANE antes de 2003.",
         "Solo cubre la modalidad de 10 años. El modo de todo el tiempo (invalidez y sobrevivencia) no está en esta versión.",
         "No sustituye la verificación del abogado responsable."])

    p = wb.create_sheet("3 PARÁMETROS NORMATIVOS")
    _encabezado(p, 1, ["Parámetro", "Valor", "Fuente", "Estado"])
    p.append(["Años de ventana", 10, "Ley 100 de 1993, art. 21", "VERIFICADO"])
    p.append(["Serie IPC", "DANE 2003-01 a 2026-07", "DANE, archivo serie de empalme (datos/ipc_dane_2003_2026.csv)", "VERIFICADO para 2003-2026; PENDIENTE antes de 2003"])
    p["D3"].fill = FILL_PEND
    for col, ancho in zip("ABCD", [24, 22, 60, 48]):
        p.column_dimensions[col].width = ancho

    e = wb.create_sheet("2 DATOS DE ENTRADA")
    e["A1"] = "Datos de entrada (celdas amarillas)"
    e["A1"].font = Font(bold=True)
    e["A3"] = "ID de expediente"
    e["B3"] = "EXP-EJEMPLO-001"
    e["A4"] = "Fecha de corte"
    e["B4"] = dt.date(2026, 6, 30)
    e["B4"].number_format = "yyyy-mm-dd"
    e["A5"] = "Años de ventana"
    e["B5"] = "='3 PARÁMETROS NORMATIVOS'!B2"
    for c_ in ("B3", "B4"):
        e[c_].fill = FILL_IN
    _encabezado(e, 7, ["Inicio", "Fin", "IBC mensual (pesos)"])
    filas_fila0 = 8
    n_filas = 30
    for i in range(n_filas):
        r_ = filas_fila0 + i
        if i < len(periodos):
            ini, fin, ibc = periodos[i]
            e.cell(r_, 1, ini).number_format = "yyyy-mm-dd"
            e.cell(r_, 2, fin).number_format = "yyyy-mm-dd"
            e.cell(r_, 3, ibc).number_format = "#,##0"
        for j in range(1, 4):
            e.cell(r_, j).fill = FILL_IN
    fila_ult = filas_fila0 + n_filas - 1
    e.column_dimensions["A"].width = 26
    e.column_dimensions["B"].width = 26
    e.column_dimensions["C"].width = 22

    b = wb.create_sheet("4 BASE DE DATOS")
    _encabezado(b, 1, ["Mes (1 del mes)", "IPC total DANE"])
    for i, ((a, m), v) in enumerate(sorted(ipc.items()), start=2):
        b.cell(i, 1, dt.date(a, m, 1)).number_format = "yyyy-mm"
        b.cell(i, 2, v)
    n_ipc = len(ipc) + 1
    b.column_dimensions["A"].width = 18
    b.column_dimensions["B"].width = 18

    m = wb.create_sheet("5 MOTOR DE CÁLCULO")
    _encabezado(m, 1, ["Inicio efectivo", "Fin efectivo", "Días", "IPC inicial", "IPC corte", "IBC actualizado", "IBC × días"])
    ventana = "'2 DATOS DE ENTRADA'!$B$4"
    anios = "'2 DATOS DE ENTRADA'!$B$5"
    for i in range(n_filas):
        r_ = filas_fila0 + i
        src = f"'2 DATOS DE ENTRADA'!"
        m.cell(r_, 1, f"=IF({src}A{r_}=\"\",\"\",MAX({src}A{r_},EDATE({ventana},-12*{anios})+1))")
        m.cell(r_, 2, f"=IF({src}B{r_}=\"\",\"\",MIN({src}B{r_},{ventana}))")
        m.cell(r_, 3, f"=IF({src}A{r_}=\"\",0,MAX(0,B{r_}-A{r_}+1))")
        m.cell(r_, 4, f"=IF(C{r_}>0,INDEX('4 BASE DE DATOS'!$B$2:$B${n_ipc},MATCH(DATE(YEAR({src}A{r_}),MONTH({src}A{r_}),1),'4 BASE DE DATOS'!$A$2:$A${n_ipc},0)),0)")
        m.cell(r_, 5, f"=IF(C{r_}>0,INDEX('4 BASE DE DATOS'!$B$2:$B${n_ipc},MATCH(DATE(YEAR({ventana}),MONTH({ventana}),1),'4 BASE DE DATOS'!$A$2:$A${n_ipc},0)),0)")
        m.cell(r_, 6, f"=IF(C{r_}>0,{src}C{r_}*E{r_}/D{r_},0)")
        m.cell(r_, 7, f"=F{r_}*C{r_}")
        for j in range(1, 8):
            m.cell(r_, j).fill = FILL_AUTO
    m.column_dimensions["A"].width = 16
    m.column_dimensions["B"].width = 16
    for col in "CDEFG":
        m.column_dimensions[col].width = 18
    m.protection.sheet = True

    res = wb.create_sheet("6 RESULTADOS")
    res["A1"] = "Resultados"
    res["A1"].font = Font(bold=True)
    res["A3"] = "Días en ventana"
    res["B3"] = f"=SUM('5 MOTOR DE CÁLCULO'!C{filas_fila0}:C{fila_ult})"
    res["A4"] = "IBL promedio actualizado (pesos)"
    res["B4"] = f"=IF(B3>0,ROUND(SUM('5 MOTOR DE CÁLCULO'!G{filas_fila0}:G{fila_ult})/B3,2),0)"
    res["A5"] = "Estado de controles"
    res["B5"] = "=IF(COUNTIF('9 CONTROL DE CALIDAD'!C3:C6,\"ERROR\")=0,\"OK\",\"REVISAR\")"
    for c_ in ("B3", "B4", "B5"):
        res[c_].fill = FILL_AUTO
    res.column_dimensions["A"].width = 34
    res.column_dimensions["B"].width = 22
    res.protection.sheet = True

    inf = wb.create_sheet("7 INFORME")
    inf["A1"] = "=\"Expediente \"&'2 DATOS DE ENTRADA'!B3&\": IBL de \"&'6 RESULTADOS'!B3&\" días en ventana = $\"&TEXT('6 RESULTADOS'!B4,\"#,##0.00\")&\". Controles: \"&'6 RESULTADOS'!B5&\".\""
    inf["A3"] = "Advertencia: la convención de días y el IPC anterior a 2003 están PENDIENTES de verificación."
    inf.column_dimensions["A"].width = 120

    c = wb.create_sheet("9 CONTROL DE CALIDAD")
    _encabezado(c, 2, ["Control", "Descripción", "Resultado"])
    rango = f"A{filas_fila0}:A{fila_ult}"
    ctrl = [
        ("C1 Fecha de corte con IPC", "Existe IPC para el mes de corte", f"=IF(ISNUMBER(MATCH(DATE(YEAR({ventana}),MONTH({ventana}),1),'4 BASE DE DATOS'!$A$2:$A${n_ipc},0)),\"OK\",\"ERROR\")"),
        ("C2 Periodos válidos", "Ningún periodo con fin anterior al inicio", f"=IF(SUMPRODUCT(('2 DATOS DE ENTRADA'!B{filas_fila0}:B{fila_ult}<>\"\")*('2 DATOS DE ENTRADA'!B{filas_fila0}:B{fila_ult}<'2 DATOS DE ENTRADA'!A{filas_fila0}:A{fila_ult}))=0,\"OK\",\"ERROR\")"),
        ("C3 Días en ventana", "Hay al menos un día dentro de la ventana", "=IF('6 RESULTADOS'!B3>0,\"OK\",\"ERROR\")"),
        ("C4 Días no superan la ventana", "Días en ventana no superan la longitud de la ventana (sin solapamiento)", f"=IF('6 RESULTADOS'!B3<={ventana}-(EDATE({ventana},-12*{anios})+1)+1,\"OK\",\"ERROR\")"),
    ]
    for i, (a, bdesc, f) in enumerate(ctrl, start=3):
        c.cell(i, 1, a)
        c.cell(i, 2, bdesc)
        c.cell(i, 3, f)
    _formato_controles(c, "C3:C6")
    c.column_dimensions["A"].width = 32
    c.column_dimensions["B"].width = 58
    c.column_dimensions["C"].width = 14

    _hoja_fuentes(wb, [
        ("Ley 100 de 1993, art. 21", "IBL de 10 años actualizado con IPC", "Verificado en texto (Gestor Normativo)", "funcionpublica.gov.co (norma.php?i=5248)"),
        ("DANE, serie IPC de empalme 2003-2026", "Índice mensual de precios al consumidor", "Archivo local verificado en el repositorio", "datos/ipc_dane_2003_2026.csv"),
    ])
    _hoja_historial(wb)
    wb.save(ruta)


def main(carpeta):
    os.makedirs(carpeta, exist_ok=True)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import verificar_p3_excel as v3
    ipc = v3.cargar_ipc()
    p9 = os.path.join(carpeta, "ALIADO_PEN09_TasaReemplazoLey797_v1.0.xlsx")
    p3 = os.path.join(carpeta, "ALIADO_PEN04_IBL10Anios_v1.0.xlsx")
    construir_p9(p9)
    construir_p3(p3, ipc, v3.PERIODOS)
    print(p9)
    print(p3)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/plantillas")
