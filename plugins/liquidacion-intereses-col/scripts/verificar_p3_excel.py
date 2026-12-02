#!/usr/bin/env python3
"""Verifica ibl_promedio (calculos_pensionales.py) contra un libro de Excel con fórmulas.

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

1. Construye un libro .xlsx sin macros con la serie IPC del DANE del repositorio y los periodos
   de prueba, con las fórmulas de la ventana de 10 años y la actualización con IPC.
2. Lo recalcula con LibreOffice (recalc.py de la plataforma).
3. Compara el IBL y los días en ventana con ibl_promedio para los mismos insumos.

Uso: python3 verificar_p3_excel.py [carpeta_salida]
Salida: código 0 si todas las comparaciones coinciden (tolerancia 0,01 pesos).
"""
import csv
import datetime as dt
import json
import os
import subprocess
import sys
from decimal import Decimal

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calculos_pensionales as cp

DIR = os.path.dirname(os.path.abspath(__file__))
SERIE = os.path.join(DIR, "..", "datos", "ipc_dane_2003_2026.csv")
RECALC = "/mnt/skills/public/xlsx/scripts/recalc.py"
FECHA_FIN = dt.date(2026, 6, 30)
ANIOS = 10
PERIODOS = [
    # (inicio, fin, ibc mensual) — incluye casos de borde
    (dt.date(2014, 1, 1), dt.date(2014, 12, 31), 1200000),   # fuera de la ventana
    (dt.date(2016, 7, 1), dt.date(2016, 12, 31), 1500000),   # inicio exacto de la ventana
    (dt.date(2016, 6, 1), dt.date(2016, 7, 31), 1000000),    # cruza el inicio de la ventana
    (dt.date(2020, 1, 1), dt.date(2020, 12, 31), 2000000),   # año bisiesto
    (dt.date(2024, 1, 1), dt.date(2024, 12, 31), 3000000),
    (dt.date(2026, 1, 1), dt.date(2026, 9, 30), 3500000),    # cruza la fecha de corte
]


def cargar_ipc():
    ipc = {}
    with open(SERIE, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            ipc[(int(r["anio"]), int(r["mes_num"]))] = float(r["ipc_total"])
    return ipc


def construir(ruta, ipc):
    wb = Workbook()
    ws_ipc = wb.active
    ws_ipc.title = "IPC"
    ws_ipc.append(["Mes", "IPC total DANE"])
    for (a, m), v in sorted(ipc.items()):
        ws_ipc.append([dt.date(a, m, 1), v])
    n_ipc = len(ipc) + 1

    ws = wb.create_sheet("P3")
    ws["A1"] = "ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S. | Prueba de IBL de 10 años (sin macros)"
    ws["A1"].font = Font(bold=True)
    ws["A3"] = "Fecha de corte (fecha_fin)"
    ws["B3"] = FECHA_FIN
    ws["A4"] = "Años de ventana"
    ws["B4"] = ANIOS
    ws["A5"] = "Inicio de ventana"
    ws["B5"] = "=EDATE(B3,-12*B4)+1"
    ws["A6"] = "IPC del mes de corte"
    ws["B6"] = f"=INDEX(IPC!$B$2:$B${n_ipc},MATCH(DATE(YEAR(B3),MONTH(B3),1),IPC!$A$2:$A${n_ipc},0))"

    cab = ["Inicio", "Fin", "IBC mensual", "Inicio efectivo", "Fin efectivo", "Días en ventana",
           "IPC inicial", "IPC final", "IBC actualizado", "IBC × días"]
    for j, c in enumerate(cab, start=1):
        ws.cell(row=8, column=j, value=c).font = Font(bold=True)
    fila0 = 9
    for i, (ini, fin, ibc) in enumerate(PERIODOS):
        r = fila0 + i
        ws.cell(r, 1, ini)
        ws.cell(r, 2, fin)
        ws.cell(r, 3, ibc)
        ws.cell(r, 4, f"=MAX(A{r},$B$5)")
        ws.cell(r, 5, f"=MIN(B{r},$B$3)")
        ws.cell(r, 6, f"=MAX(0,E{r}-D{r}+1)")
        ws.cell(r, 7, f"=IF(F{r}>0,INDEX(IPC!$B$2:$B${n_ipc},MATCH(DATE(YEAR(A{r}),MONTH(A{r}),1),IPC!$A$2:$A${n_ipc},0)),0)")
        ws.cell(r, 8, f"=IF(F{r}>0,$B$6,0)")
        ws.cell(r, 9, f"=IF(F{r}>0,C{r}*H{r}/G{r},0)")
        ws.cell(r, 10, f"=I{r}*F{r}")
    ult = fila0 + len(PERIODOS) - 1
    res = ult + 3
    ws.cell(res, 1, "Días en ventana").font = Font(bold=True)
    ws.cell(res, 2, f"=SUM(F{fila0}:F{ult})")
    ws.cell(res + 1, 1, "IBL promedio actualizado").font = Font(bold=True)
    ws.cell(res + 1, 2, f"=IF(B{res}>0,ROUND(SUM(J{fila0}:J{ult})/B{res},2),0)")
    wb.save(ruta)
    return res


def recalcular(ruta):
    salida = subprocess.run([sys.executable, RECALC, ruta, "120"], capture_output=True, text=True, timeout=300)
    try:
        return json.loads(salida.stdout)
    except json.JSONDecodeError:
        return {"status": "no_json", "raw": salida.stdout[-400:], "err": salida.stderr[-400:]}


def comparar(ruta, res_fila, ipc):
    wb = load_workbook(ruta, data_only=True)
    ws = wb["P3"]
    dias_xl = ws.cell(res_fila, 2).value
    ibl_xl = ws.cell(res_fila + 1, 2).value
    ref = cp.ibl_promedio(PERIODOS, FECHA_FIN, ipc, anios=ANIOS)
    dias_py = ref["dias_en_ventana"]
    ibl_py = float(ref["ibl"])
    ok_dias = dias_xl == dias_py
    ok_ibl = ibl_xl is not None and abs(float(ibl_xl) - ibl_py) <= 0.01
    return {
        "dias_excel": dias_xl, "dias_python": dias_py, "ok_dias": ok_dias,
        "ibl_excel": ibl_xl, "ibl_python": ibl_py, "ok_ibl": ok_ibl,
        "inicio_ventana_python": ref["ventana_inicio"].isoformat(),
    }


def main(carpeta):
    os.makedirs(carpeta, exist_ok=True)
    ruta = os.path.join(carpeta, "PRUEBA_P3_IBL_10_ANIOS.xlsx")
    ipc = cargar_ipc()
    fila = construir(ruta, ipc)
    rc = recalcular(ruta)
    print("Recalculo LibreOffice:", json.dumps(rc, ensure_ascii=False))
    if rc.get("status") != "success" or rc.get("total_errors", 1) != 0:
        print("El libro no recalculó sin errores; no se comparan resultados.")
        return 2
    r = comparar(ruta, fila, ipc)
    for k, v in r.items():
        print(f"{k}: {v}")
    return 0 if (r["ok_dias"] and r["ok_ibl"]) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(DIR, "..", "biblioteca")))
