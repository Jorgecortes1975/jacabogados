#!/usr/bin/env python3
"""Verifica tasa_reemplazo_ley797 contra un libro de Excel con fórmulas (sin macros).

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

Los casos y los valores esperados son los mismos de tests/test_calculos_pensionales.py.
El libro se recalcula con LibreOffice y se compara celda por celda con la referencia en Python
y con los valores esperados de las pruebas.

Uso: python3 verificar_p9_excel.py [carpeta_salida]
"""
import json, os, subprocess, sys
from decimal import Decimal

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calculos_pensionales as cp

RECALC = "/mnt/skills/public/xlsx/scripts/recalc.py"

# (ibl, smlmv, semanas, semanas_minimas, tasa_esperada, mesada_esperada, cumple_esperado)
# Valores esperados tomados de los comentarios y aserciones de tests/test_calculos_pensionales.py
CASOS = [
    (3000000, 1300000, 1500, 1300, "70.3462", "2110384.62", True),
    (500000, 1300000, 2000, 1300, "80", "1300000", True),
    (3000000, 1300000, 1200, 1300, "64.3462", None, False),
    (3000000, 1300000, 1300, 1300, "64.3462", None, True),
    (3000000, 1300000, 1349, 1300, "64.3462", None, True),
    (200000000, 1300000, 1500, 1300, "0", "1300000", True),
    (0, 1300000, 1500, 1300, "71.5", "1300000", True),
    (3000000, 1300000, 1500, 1000, "79.3462", None, True),
]


def construir(ruta):
    wb = Workbook()
    ws = wb.active
    ws.title = "P9"
    ws["A1"] = "ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S. | Prueba de tasa de reemplazo Ley 797 (sin macros)"
    ws["A1"].font = Font(bold=True)
    cab = ["IBL", "SMLMV", "Semanas", "Semanas mínimas", "Tasa 65,5", "Bloques 50 semanas", "Incremento",
           "s = IBL/SMLMV", "Base 65,5 − 0,5 s", "Tasa aplicada (%)", "Mesada", "Mesada tras mínimo", "Cumple semanas"]
    for j, c in enumerate(cab, start=1):
        ws.cell(3, j, c).font = Font(bold=True)
    for i, (ibl, smlmv, sem, minimo, *_r) in enumerate(CASOS):
        r = 4 + i
        ws.cell(r, 1, ibl)
        ws.cell(r, 2, smlmv)
        ws.cell(r, 3, sem)
        ws.cell(r, 4, minimo)
        ws.cell(r, 5, 65.5)
        ws.cell(r, 6, f"=INT(MAX(0,C{r}-D{r})/50)")
        ws.cell(r, 7, f"=1.5*F{r}")
        ws.cell(r, 8, f"=A{r}/B{r}")
        ws.cell(r, 9, f"=E{r}-0.5*H{r}")
        ws.cell(r, 10, f"=MIN(80,MAX(0,I{r}+G{r}))")
        ws.cell(r, 11, f"=A{r}*J{r}/100")
        ws.cell(r, 12, f"=MAX(K{r},B{r})")
        ws.cell(r, 13, f"=IF(C{r}>=D{r},\"SI\",\"NO\")")
    wb.save(ruta)


def recalcular(ruta):
    p = subprocess.run([sys.executable, RECALC, ruta, "120"], capture_output=True, text=True, timeout=300)
    try:
        return json.loads(p.stdout)
    except json.JSONDecodeError:
        return {"status": "no_json", "raw": p.stdout[-300:]}


def comparar(ruta):
    ws = load_workbook(ruta, data_only=True)["P9"]
    errores = 0
    for i, (ibl, smlmv, sem, minimo, tasa_exp, mesada_exp, cumple_exp) in enumerate(CASOS):
        r = 4 + i
        tasa_xl = ws.cell(r, 10).value
        mesada_xl = ws.cell(r, 12).value
        cumple_xl = ws.cell(r, 13).value == "SI"
        ref = cp.tasa_reemplazo_ley797(ibl, smlmv, sem, semanas_minimas=minimo)
        ok_tasa_excel_py = abs(float(tasa_xl) - float(ref["tasa_pct"])) <= 0.0001
        ok_tasa_test = abs(float(tasa_xl) - float(tasa_exp)) <= 0.0001
        ok_mesada = (mesada_exp is None) or abs(float(mesada_xl) - float(mesada_exp)) <= 0.01
        ok_mesada_py = abs(float(mesada_xl) - float(ref["mesada"])) <= 0.01
        ok_cumple = cumple_xl == cumple_exp == ref["cumple_semanas_minimas"]
        estado = all([ok_tasa_excel_py, ok_tasa_test, ok_mesada, ok_mesada_py, ok_cumple])
        errores += 0 if estado else 1
        print(f"caso {i+1}: IBL={ibl} SMLMV={smlmv} sem={sem} min={minimo} | "
              f"Excel tasa={float(tasa_xl):.4f} py={float(ref['tasa_pct']):.4f} test={tasa_exp} | "
              f"mesada Excel={float(mesada_xl):.2f} py={float(ref['mesada']):.2f} | "
              f"cumple={cumple_xl} | {'OK' if estado else 'DIFIERE'}")
    return errores


def main(carpeta):
    os.makedirs(carpeta, exist_ok=True)
    ruta = os.path.join(carpeta, "PRUEBA_P9_TASA_LEY797.xlsx")
    construir(ruta)
    rc = recalcular(ruta)
    print("Recalculo LibreOffice:", json.dumps(rc, ensure_ascii=False))
    if rc.get("status") != "success" or rc.get("total_errors", 1) != 0:
        print("El libro no recalculó sin errores.")
        return 2
    n = comparar(ruta)
    print("Casos con diferencias:", n, "de", len(CASOS))
    return 0 if n == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/verif_p9"))
