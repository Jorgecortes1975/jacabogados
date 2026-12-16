#!/usr/bin/env python3
"""Construye la plantilla institucional ALIADO_PEN07_IndemnizacionSustitutiva v1.1 (sin macros).

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

Versión institucional nueva que sustituye, para uso del despacho, la plantilla P6 auditada en
casos/auditoria_P6_indemnizacion_sustitutiva.md. No modifica ningún otro libro de la biblioteca.
Referencia de cálculo: scripts/indemnizacion_sustitutiva.py (mismos insumos, mismos resultados).

Correcciones de los hallazgos 1 a 3 de la auditoría:
  1. Días por resta de fechas reales (fin − inicio + 1), sin DAYS sobre texto ni IFERROR que
     convierta un error en cero. Un periodo sin fechas reales o con cero días marca ERROR.
  2. Inicio y fin se diligencian como fechas (validación de datos de tipo fecha); el mes se
     obtiene con DATE(YEAR(),MONTH(),1) y la búsqueda es exacta (MATCH tipo 0).
  3. Periodos anteriores a enero de 1967, o sin porcentaje verificado en la BASE DE DATOS,
     marcan ERROR y bloquean el resultado, en lugar de contarse con 0 % en el promedio.

Versión 1.1 (16 de diciembre de 2026): incorpora el texto legal verificado del art. 37 de la
Ley 100 de 1993 y del art. 9 de la Ley 797 de 2003 (edad, semanas mínimas y semana de 7 días),
y marca PENDIENTE DE VERIFICACIÓN el incremento de semanas para mujeres del art. 9. No cambia
ninguna fórmula ni ningún resultado de la versión 1.0.

Uso: python3 construir_pen07_institucional.py <carpeta_salida>
"""
import csv
import datetime as dt
import os
import sys

from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.worksheet.datavalidation import DataValidation

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import construir_plantillas_institucionales as base  # noqa: E402
import indemnizacion_sustitutiva as isv  # noqa: E402

SERIE_IPC = os.path.join(DIR, "..", "datos", "ipc_dane_2003_2026.csv")
NOMBRE = "ALIADO_PEN07_IndemnizacionSustitutiva_v1.1.xlsx"
FECHA_VERIFICACION = dt.date(2026, 12, 16)
FECHA_VERIFICACION_V10 = dt.date(2026, 12, 11)

TEXTO_ART37 = ("Ley 100 de 1993, art. 37: \"Las personas que habiendo cumplido la edad para obtener la pensión de vejez no hayan cotizado el mínimo de semanas exigidas, y declaren su imposibilidad de continuar cotizando, tendrán derecho a recibir, en sustitución, una indemnización equivalente a un salario base de liquidación promedio semanal multiplicado por el número de semanas cotizadas; al resultado así obtenido se le aplica el promedio ponderado de los porcentajes sobre los cuales haya cotizado el afiliado.\"")
TEXTO_ART9_PAR2 = ("Ley 797 de 2003, art. 9 (art. 33 de la Ley 100), parágrafo 2: \"se entiende por semana cotizada el periodo de siete (7) días calendario.\"")
NOTA_MUJERES = ("Incremento de semanas del art. 9, numeral 2, inciso 2 (de 1.000 a 1.300 semanas en 2015) en relación con las mujeres: PENDIENTE DE VERIFICACIÓN. El texto del Gestor Normativo (consulta del 16-12-2026) no trae nota de inexequibilidad sobre ese inciso; la nota del proyecto basada en la Secretaría del Senado sí la registra, con efectos diferidos. Mientras no se verifique la providencia y su alcance, no se aplica ningún número de semanas distinto por sexo.")
N_FILAS = 60
FILA0 = 10
E = "'2 DATOS DE ENTRADA'!"
P = "'3 PARÁMETROS NORMATIVOS'!"
M = "'5 MOTOR DE CÁLCULO'!"

EJEMPLO = {
    "expediente": "EXP-EJEMPLO-001",
    "cliente": "CLI-EJEMPLO-001",
    "fecha_reclamacion": dt.date(2024, 6, 30),
    "edad_cumplida": "SI",
    "declara_imposibilidad": "SI",
    "periodos": [
        (dt.date(2008, 1, 1), dt.date(2008, 12, 31), 1000000),
        (dt.date(2012, 1, 1), dt.date(2012, 6, 30), 2000000),
        (dt.date(2016, 3, 1), dt.date(2016, 12, 31), 2500000),
    ],
}


def cargar_ipc():
    ipc = {}
    with open(SERIE_IPC, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            ipc[(int(r["anio"]), int(r["mes_num"]))] = float(r["ipc_total"])
    return ipc


def _lookup(col_valor, celda_mes, n):
    """Búsqueda exacta por mes; devuelve "" si el mes no existe o la celda está vacía."""
    idx = f"INDEX('4 BASE DE DATOS'!${col_valor}$2:${col_valor}${n},MATCH({celda_mes},'4 BASE DE DATOS'!$A$2:$A${n},0))"
    return f"IFERROR(IF({idx}=\"\",\"\",{idx}),\"\")"


def construir_pen07(ruta, ipc, caso=None):
    caso = caso or EJEMPLO
    wb = Workbook()
    wb.remove(wb.active)
    base._hoja_portada(
        wb, "ALIADO_PEN07_IndemnizacionSustitutiva",
        "Indemnización sustitutiva de la pensión de vejez (Ley 100 de 1993, art. 37). Versión 1.1",
        "PENDIENTE_ACTUALIZACION",
        "Salario base semanal × semanas cotizadas × promedio ponderado de los porcentajes de cotización, "
        "con días por resta de fechas, búsqueda exacta por mes y bloqueo de periodos sin porcentaje verificado.")
    base._hoja_manual(wb,
        [("Finalidad", ["Liquidar la indemnización sustitutiva de la pensión de vejez (Ley 100 de 1993, art. 37) a partir de la historia laboral por periodos."]),
         ("Texto legal verificado (Gestor Normativo, 2026-12-16)", [TEXTO_ART37, TEXTO_ART9_PAR2,
                          "Ley 797 de 2003, art. 9 (art. 33 de la Ley 100), numeral 1: 55 años mujer y 60 hombre; desde el 1 de enero de 2014, 57 y 62. "
                          "Numeral 2: 1.000 semanas en cualquier tiempo; +50 en 2005 y +25 por año desde 2006 hasta 1.300 en 2015.",
                          NOTA_MUJERES]),
         ("Requisitos previos", ["Historia laboral con fecha inicial, fecha final y salario mensual de cada periodo.",
                                 "Fecha de la reclamación (su mes fija el IPC final).",
                                 "Constancia de la edad cumplida y de la declaración de imposibilidad de seguir cotizando."]),
         ("Pasos", ["1. Diligencie las celdas amarillas de DATOS DE ENTRADA. Las fechas deben ser fechas de Excel (no texto); la validación rechaza otro tipo de dato.",
                    "2. Un periodo que cruce un cambio de porcentaje (por ejemplo, de 2003 a 2004) debe dividirse en dos filas.",
                    "3. Revise CONTROL DE CALIDAD. Si un control dice ERROR, el resultado aparece como BLOQUEADO.",
                    "4. Lea RESULTADOS e INFORME. Para un nuevo asunto, copie el libro limpio de la biblioteca."]),
         ("Metodología", ["Días = fin − inicio + 1.  Semanas = días / 7 (Ley 797 de 2003, art. 9, parágrafo 2).",
                          "Salario indexado = salario × IPC del mes de reclamación / IPC del mes final del periodo.",
                          "Salario base semanal = (Σ semanas × salario indexado / Σ semanas) / 30 × 7.",
                          "Porcentaje ponderado = Σ (semanas × porcentaje) / Σ semanas.",
                          "Indemnización = salario base semanal × Σ semanas × porcentaje ponderado / 100."]),
        ],
        ["Periodos anteriores a enero de 1967 o anteriores al 1 de abril de 1994 sin porcentaje verificado: el cálculo se bloquea. La regla para esos periodos está PENDIENTE de definición normativa (régimen del ISS, Decreto 3041 de 1966 y siguientes, no verificados).",
         "La serie IPC del repositorio cubre 2003-01 a 2026-07. Periodos que terminan antes de 2003 se bloquean hasta cargar una serie verificada del DANE.",
         "Mes de indexación: mes final de cada periodo, como en P6. Decisión PENDIENTE de unificación con el IBL (hallazgo 4 de la auditoría).",
         "No modela semanas mínimas, régimen de transición ni regímenes especiales. No sustituye la revisión del abogado responsable.",
         NOTA_MUJERES])

    # ------------------------------------------------------------ parámetros
    p = wb.create_sheet("3 PARÁMETROS NORMATIVOS")
    base._encabezado(p, 1, ["Parámetro", "Valor", "Fuente", "Estado"])
    p.append(["Días por semana", 7, "Ley 797 de 2003, art. 9, parágrafo 2", "VERIFICADO (Gestor Normativo, 2026-12-11)"])
    p.append(["Días por mes (salario base semanal)", 30, "Convención de la plantilla P6 (salario mensual / 30 × 7)", "PENDIENTE de fuente normativa expresa"])
    p.append(["Primer mes con porcentaje admisible", dt.date(1967, 1, 1), "Inicio de la serie de porcentajes de P6 (hallazgo 3)", "Regla anterior a 1967 PENDIENTE"])
    p.append(["Vigencia del Sistema General de Pensiones", dt.date(1994, 4, 1), "Ley 100 de 1993, art. 151", "VERIFICADO (Gestor Normativo, 2026-12-11)"])
    # Filas informativas (v1.1): no alimentan fórmulas. Las filas 2 a 5 conservan su posición.
    v11 = "VERIFICADO (Gestor Normativo, 2026-12-16)"
    p.append(["Edad de pensión de vejez desde 2014: mujer / hombre", "57 / 62", "Ley 797 de 2003, art. 9 (art. 33 Ley 100), num. 1", v11])
    p.append(["Semanas mínimas: 1.000 con incremento hasta 1.300 en 2015", 1300, "Ley 797 de 2003, art. 9 (art. 33 Ley 100), num. 2", v11 + "; ver fila siguiente"])
    p.append(["Incremento de semanas para mujeres (num. 2, inc. 2)", "No se aplica", "Ley 797 de 2003, art. 9; nota de inexequibilidad según el Senado, ausente en el Gestor Normativo", "PENDIENTE DE VERIFICACIÓN"])
    p["D8"].fill = base.FILL_PEND
    p["B4"].number_format = "yyyy-mm"
    p["B5"].number_format = "yyyy-mm-dd"
    p["D3"].fill = base.FILL_PEND
    p["D4"].fill = base.FILL_PEND
    for col, ancho in zip("ABCD", [40, 14, 62, 44]):
        p.column_dimensions[col].width = ancho

    # ------------------------------------------------------------ entrada
    e = wb.create_sheet("2 DATOS DE ENTRADA")
    e["A1"] = "Datos de entrada (celdas amarillas)"
    e["A1"].font = Font(bold=True)
    campos = [("ID de expediente", caso["expediente"]), ("ID de cliente", caso["cliente"]),
              ("Fecha de reclamación", caso["fecha_reclamacion"]),
              ("Edad de pensión cumplida (SI/NO)", caso["edad_cumplida"]),
              ("Declara imposibilidad de seguir cotizando (SI/NO)", caso["declara_imposibilidad"])]
    for i, (k, v) in enumerate(campos, start=3):
        e.cell(i, 1, k)
        c = e.cell(i, 2, v)
        c.fill = base.FILL_IN
    e["B5"].number_format = "yyyy-mm-dd"
    base._encabezado(e, FILA0 - 1, ["Fecha inicial", "Fecha final", "Salario mensual (pesos)"])
    ult = FILA0 + N_FILAS - 1
    for i in range(N_FILAS):
        r = FILA0 + i
        if i < len(caso["periodos"]):
            ini, fin, sal = caso["periodos"][i]
            e.cell(r, 1, ini)
            e.cell(r, 2, fin)
            e.cell(r, 3, sal)
        e.cell(r, 1).number_format = "yyyy-mm-dd"
        e.cell(r, 2).number_format = "yyyy-mm-dd"
        e.cell(r, 3).number_format = "#,##0"
        for j in (1, 2, 3):
            e.cell(r, j).fill = base.FILL_IN
    dv_fecha = DataValidation(type="date", operator="between", formula1="DATE(1900,1,1)", formula2="DATE(2100,12,31)",
                              allow_blank=True, showErrorMessage=True,
                              errorTitle="Fecha inválida", error="Ingrese una fecha de calendario (no texto).")
    e.add_data_validation(dv_fecha)
    dv_fecha.add("B5")
    dv_fecha.add(f"A{FILA0}:B{ult}")
    dv_sal = DataValidation(type="decimal", operator="greaterThan", formula1="0", allow_blank=True,
                            showErrorMessage=True, error="El salario debe ser mayor que cero.")
    e.add_data_validation(dv_sal)
    dv_sal.add(f"C{FILA0}:C{ult}")
    dv_si = DataValidation(type="list", formula1='"SI,NO"', allow_blank=False, showErrorMessage=True)
    e.add_data_validation(dv_si)
    dv_si.add("B6")
    dv_si.add("B7")
    for col, ancho in zip("ABC", [48, 22, 24]):
        e.column_dimensions[col].width = ancho

    # ------------------------------------------------------------ base de datos
    b = wb.create_sheet("4 BASE DE DATOS")
    base._encabezado(b, 1, ["Mes", "Porcentaje de cotización (%)", "Fuente del porcentaje", "IPC total DANE"])
    tasas = isv.porcentajes_verificados()
    fila = 2
    anio, mes = 1967, 1
    while (anio, mes) <= (2026, 12):
        b.cell(fila, 1, dt.date(anio, mes, 1)).number_format = "yyyy-mm"
        t = tasas.get((anio, mes))
        if t is not None:
            b.cell(fila, 2, float(t))
            b.cell(fila, 3, "Decreto 4982 de 2007, art. 1" if anio >= 2008 else
                   ("Ley 797 de 2003, art. 7" if anio >= 2003 else "Ley 100 de 1993, arts. 20 y 151"))
        else:
            b.cell(fila, 3, "PENDIENTE DE VERIFICACIÓN").fill = base.FILL_PEND
        if (anio, mes) in ipc:
            b.cell(fila, 4, ipc[(anio, mes)])
        fila += 1
        anio, mes = (anio + 1, 1) if mes == 12 else (anio, mes + 1)
    n = fila - 1
    for col, ancho in zip("ABCD", [12, 26, 36, 16]):
        b.column_dimensions[col].width = ancho
    b.protection.sheet = True

    # ------------------------------------------------------------ motor
    m = wb.create_sheet("5 MOTOR DE CÁLCULO")
    m["A1"] = "Motor de cálculo (fórmulas, no editar)"
    m["A1"].font = Font(bold=True)
    m["A2"] = "Mes de reclamación"
    m["B2"] = f"=IF(ISNUMBER({E}B5),DATE(YEAR({E}B5),MONTH({E}B5),1),\"\")"
    m["B2"].number_format = "yyyy-mm"
    m["C2"] = "IPC de reclamación"
    m["D2"] = "=" + _lookup("D", "B2", n)
    base._encabezado(m, FILA0 - 1, ["Con datos", "Fechas reales", "Días", "Mes final", "Mes inicial",
                                     "% mes final", "% mes inicial", "IPC mes final", "Semanas",
                                     "Salario indexado", "Semanas × salario", "Semanas × %", "Fila"])
    for i in range(N_FILAS):
        r = FILA0 + i
        a, bb, c = f"{E}A{r}", f"{E}B{r}", f"{E}C{r}"
        m.cell(r, 1, f"=IF(COUNTA({a}:{c})>0,1,0)")
        m.cell(r, 2, f"=IF(A{r}=0,1,IF(AND(ISNUMBER({a}),ISNUMBER({bb})),1,0))")
        m.cell(r, 3, f"=IF(AND(A{r}=1,B{r}=1),{bb}-{a}+1,0)")
        m.cell(r, 4, f"=IF(C{r}>0,DATE(YEAR({bb}),MONTH({bb}),1),\"\")").number_format = "yyyy-mm"
        m.cell(r, 5, f"=IF(C{r}>0,DATE(YEAR({a}),MONTH({a}),1),\"\")").number_format = "yyyy-mm"
        m.cell(r, 6, f"=IF(C{r}>0,{_lookup('B', f'D{r}', n)},\"\")")
        m.cell(r, 7, f"=IF(C{r}>0,{_lookup('B', f'E{r}', n)},\"\")")
        m.cell(r, 8, f"=IF(C{r}>0,{_lookup('D', f'D{r}', n)},\"\")")
        m.cell(r, 9, f"=C{r}/{P}$B$2")
        m.cell(r, 10, f"=IF(AND(C{r}>0,ISNUMBER(H{r}),ISNUMBER($D$2),ISNUMBER({c})),{c}*$D$2/H{r},0)")
        m.cell(r, 11, f"=I{r}*J{r}")
        m.cell(r, 12, f"=IF(ISNUMBER(F{r}),I{r}*F{r},0)")
        m.cell(r, 13, (f"=IF(A{r}=0,\"\",IF(AND(B{r}=1,C{r}>0,ISNUMBER(F{r}),ISNUMBER(G{r}),F{r}=G{r},"
                       f"ISNUMBER(H{r}),ISNUMBER({c}),{c}>0,{a}>={P}$B$4,{bb}<={E}$B$5),\"OK\",\"ERROR\"))"))
        for j in range(1, 14):
            m.cell(r, j).fill = base.FILL_AUTO
    m.protection.sheet = True
    rng = lambda col: f"{M}{col}{FILA0}:{col}{ult}"  # noqa: E731

    # ------------------------------------------------------------ control
    c = wb.create_sheet("9 CONTROL DE CALIDAD")
    base._encabezado(c, 2, ["Control", "Descripción", "Resultado"])
    ctrl = [
        ("C1 Expediente identificado", "ID de expediente no vacío", f"=IF(LEN({E}B3)>0,\"OK\",\"ERROR\")"),
        ("C2 Cliente identificado", "ID de cliente no vacío", f"=IF(LEN({E}B4)>0,\"OK\",\"ERROR\")"),
        ("C3 Fecha de reclamación", "Es una fecha y tiene IPC en la BASE DE DATOS", f"=IF(ISNUMBER({M}D2),\"OK\",\"ERROR\")"),
        ("C4 Hay periodos", "Al menos un periodo diligenciado", f"=IF(SUM({rng('A')})>0,\"OK\",\"ERROR\")"),
        ("C5 Fechas reales (hallazgos 1 y 2)", "Inicio y fin de cada periodo son fechas, no textos", f"=IF(SUM({rng('B')})={N_FILAS},\"OK\",\"ERROR\")"),
        ("C6 Días positivos (hallazgo 1)", "Ningún periodo con cero o menos días", f"=IF(COUNTIFS({rng('A')},1,{rng('C')},\"<=0\")=0,\"OK\",\"ERROR\")"),
        ("C7 Sin periodos anteriores a 1967 (hallazgo 3)", "Ningún periodo inicia antes del primer mes admisible",
         f"=IF(SUMPRODUCT(({rng('A')}=1)*({rng('B')}=1)*({E}A{FILA0}:A{ult}<{P}$B$4))=0,\"OK\",\"ERROR\")"),
        ("C8 Porcentaje verificado (hallazgo 3)", "Cada periodo tiene porcentaje verificado, igual al inicio y al final",
         f"=IF(SUMPRODUCT(({rng('C')}>0)*(({rng('F')}=\"\")+({rng('G')}=\"\")+({rng('F')}<>{rng('G')})>0))=0,\"OK\",\"ERROR\")"),
        ("C9 IPC del mes final", "Cada periodo tiene IPC del DANE en la BASE DE DATOS",
         f"=IF(SUMPRODUCT(({rng('C')}>0)*({rng('H')}=\"\"))=0,\"OK\",\"ERROR\")"),
        ("C10 Filas completas", "Todas las filas diligenciadas pasan sus validaciones (salario > 0, fin ≤ reclamación)",
         f"=IF(COUNTIF({rng('M')},\"ERROR\")=0,\"OK\",\"ERROR\")"),
        ("C11 Edad cumplida (art. 37)", "Condición legal declarada", f"=IF({E}B6=\"SI\",\"OK\",\"ERROR\")"),
        ("C12 Declaración de imposibilidad (art. 37)", "Condición legal declarada", f"=IF({E}B7=\"SI\",\"OK\",\"ERROR\")"),
    ]
    for i, (a, d, f) in enumerate(ctrl, start=3):
        c.cell(i, 1, a)
        c.cell(i, 2, d)
        c.cell(i, 3, f)
    base._formato_controles(c, "C3:C14")
    c["A16"] = "Controles de datos (C1 a C10)"
    c["C16"] = "=IF(COUNTIF(C3:C12,\"ERROR\")=0,\"OK\",\"ERROR\")"
    c["A17"] = "Condiciones del art. 37 (C11 y C12)"
    c["C17"] = "=IF(COUNTIF(C13:C14,\"ERROR\")=0,\"OK\",\"ERROR\")"
    for col, ancho in zip("ABC", [44, 70, 14]):
        c.column_dimensions[col].width = ancho

    # ------------------------------------------------------------ resultados
    ok = "'9 CONTROL DE CALIDAD'!$C$16=\"OK\""
    r_ = wb.create_sheet("6 RESULTADOS")
    r_["A1"] = "Resultados"
    r_["A1"].font = Font(bold=True)
    res = [
        ("Días cotizados", f"=IF({ok},SUM({rng('C')}),\"BLOQUEADO\")"),
        ("Semanas cotizadas", f"=IF({ok},SUM({rng('I')}),\"BLOQUEADO\")"),
        ("Salario base semanal (pesos)", f"=IF({ok},SUM({rng('K')})/SUM({rng('I')})/{P}$B$3*{P}$B$2,\"BLOQUEADO\")"),
        ("Porcentaje ponderado (%)", f"=IF({ok},SUM({rng('L')})/SUM({rng('I')}),\"BLOQUEADO\")"),
        ("Indemnización sustitutiva (pesos)", f"=IF({ok},ROUND(B5*B4*B6/100,2),\"BLOQUEADO\")"),
        ("Condiciones del art. 37", "=IF('9 CONTROL DE CALIDAD'!$C$17=\"OK\",\"CUMPLIDAS\",\"NO ACREDITADAS\")"),
        ("Estado de controles", "=IF(COUNTIF('9 CONTROL DE CALIDAD'!C3:C14,\"ERROR\")=0,\"OK\",\"REVISAR\")"),
    ]
    for i, (k, f) in enumerate(res, start=3):
        r_.cell(i, 1, k).font = Font(bold=True)
        r_.cell(i, 2, f).fill = base.FILL_AUTO
    r_["B5"].number_format = "#,##0.00"
    r_["B7"].number_format = "#,##0.00"
    r_.column_dimensions["A"].width = 36
    r_.column_dimensions["B"].width = 22
    r_.protection.sheet = True

    inf = wb.create_sheet("7 INFORME")
    inf["A1"] = "Informe"
    inf["A1"].font = Font(bold=True)
    inf["A3"] = ("=IF('6 RESULTADOS'!B9=\"OK\",\"Expediente \"&'2 DATOS DE ENTRADA'!B3&\": indemnización sustitutiva de $\""
                 "&TEXT('6 RESULTADOS'!B7,\"#,##0.00\")&\" por \"&TEXT('6 RESULTADOS'!B4,\"0.00\")&\" semanas, con porcentaje ponderado de \""
                 "&TEXT('6 RESULTADOS'!B6,\"0.0000\")&\" %.\",\"Expediente \"&'2 DATOS DE ENTRADA'!B3&\": liquidación BLOQUEADA o condiciones no acreditadas. Revise CONTROL DE CALIDAD.\")")
    inf["A5"] = "Advertencia: periodos anteriores a 1994 sin porcentaje verificado, IPC anterior a 2003 y mes de indexación quedan PENDIENTES."
    inf["A6"] = "Advertencia: el incremento de semanas para mujeres del art. 9 de la Ley 797 de 2003 queda PENDIENTE DE VERIFICACIÓN; la plantilla no distingue por sexo."
    inf.column_dimensions["A"].width = 130

    v = FECHA_VERIFICACION_V10.isoformat()
    v11 = FECHA_VERIFICACION.isoformat()
    base._hoja_fuentes(wb, [
        ("Ley 100 de 1993, art. 37", "Fórmula de la indemnización sustitutiva y condiciones (edad, declaración de imposibilidad). Texto literal en MANUAL DE USO", f"Verificado en texto ({v11}); el Gestor no registra modificación del artículo", "funcionpublica.gov.co/eva/gestornormativo/norma.php?i=5248"),
        ("Ley 797 de 2003, art. 9, parágrafo 2", "Semana cotizada = 7 días calendario", f"Verificado en texto ({v11})", "funcionpublica.gov.co/eva/gestornormativo/norma.php?i=7223"),
        ("Ley 797 de 2003, art. 9, numerales 1 y 2", "Edad (57 mujer y 62 hombre desde 2014) y semanas mínimas (hasta 1.300 en 2015). Informativo: no alimenta fórmulas", f"Verificado en texto ({v11})", "funcionpublica.gov.co/eva/gestornormativo/norma.php?i=7223"),
        ("Ley 797 de 2003, art. 9, num. 2, inc. 2, respecto de las mujeres", "Posible inexequibilidad con efectos diferidos del incremento de semanas", "PENDIENTE DE VERIFICACIÓN: el Gestor no la anota; la nota del Senado sí. Providencia no identificada ni leída", "secretariasenado.gov.co/senado/basedoc/ley_0797_2003.html (no consultada en esta versión)"),
        ("Ley 100 de 1993, arts. 20 (original) y 151", "Tasas 1994 (8 % + 3,5 %), 1995 (9 % + 3,5 %), 1996 en adelante (10 % + 3,5 %); vigencia 1 de abril de 1994", f"Verificado en texto ({v})", "funcionpublica.gov.co/eva/gestornormativo/norma.php?i=5248"),
        ("Ley 797 de 2003, art. 7", "13,5 %; +1 % en 2004; +0,5 % en 2005; +0,5 % en 2006", f"Verificado en texto ({v})", "funcionpublica.gov.co/eva/gestornormativo/norma.php?i=7223"),
        ("Decreto 4982 de 2007, art. 1", "16 % desde el 1 de enero de 2008", f"Verificado en texto ({v})", "funcionpublica.gov.co/eva/gestornormativo/norma.php?i=28144"),
        ("DANE, serie IPC de empalme 2003-2026", "IPC mensual para indexar salarios", "Archivo local del repositorio; PENDIENTE antes de 2003", "datos/ipc_dane_2003_2026.csv"),
        ("Régimen del ISS anterior a 1994 (Decreto 3041 de 1966 y siguientes)", "Porcentajes de cotización 1967-1994", "PENDIENTE DE VERIFICACIÓN", "No consultado"),
    ])
    ws_h = wb.create_sheet("10 HISTORIAL")
    base._encabezado(ws_h, 1, ["Versión", "Fecha", "Cambio", "Responsable"])
    ws_h.append(["1.0", v, "Versión institucional nueva a partir de la auditoría de P6: días por resta de fechas, "
                 "búsqueda exacta por mes, bloqueo de periodos sin porcentaje verificado y controles del art. 37.",
                 "ALIADO – equipo de automatización"])
    ws_h.append(["1.1", v11, "Texto legal verificado del art. 37 (Ley 100) y del art. 9 (Ley 797) en MANUAL, PARÁMETROS y FUENTES; "
                 "incremento de semanas para mujeres marcado PENDIENTE DE VERIFICACIÓN. Sin cambios en fórmulas ni resultados.",
                 "ALIADO – equipo de automatización"])
    for col, ancho in zip("ABCD", [10, 14, 100, 30]):
        ws_h.column_dimensions[col].width = ancho

    orden = ["0 PORTADA", "1 MANUAL DE USO", "2 DATOS DE ENTRADA", "3 PARÁMETROS NORMATIVOS", "4 BASE DE DATOS",
             "5 MOTOR DE CÁLCULO", "6 RESULTADOS", "7 INFORME", "8 FUENTES OFICIALES", "9 CONTROL DE CALIDAD", "10 HISTORIAL"]
    wb._sheets = [wb[s] for s in orden]
    wb.save(ruta)
    return ruta


def main(carpeta):
    os.makedirs(carpeta, exist_ok=True)
    ruta = construir_pen07(os.path.join(carpeta, NOMBRE), cargar_ipc())
    print(ruta)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(DIR, "..", "biblioteca", "plantillas"))
