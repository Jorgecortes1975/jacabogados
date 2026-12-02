#!/usr/bin/env python3
"""Actualiza y valida la serie del IPC del DANE usada por las plantillas.

Uso:
  python3 ipc_oficial.py importar <archivo_dane.xlsx> [--salida datos/ipc_dane.csv]
      Lee el archivo de empalme del DANE (hoja con filas 'Mes' y columnas por año),
      valida la serie y escribe el CSV. Falla si encuentra datos repetidos en meses
      consecutivos, años o meses faltantes, o valores no numéricos.

  python3 ipc_oficial.py auditar <plantilla.xlsm> [...] [--serie datos/ipc_dane.csv]
      Compara la hoja IPC de cada plantilla con la serie oficial y reporta:
      meses con valor distinto, valores repetidos sin respaldo oficial y meses vacíos
      después del último dato oficial.

Principio: un dato sin fuente oficial no se usa. El script nunca rellena huecos.
"""
import argparse
import csv
import os
import re
import sys
from collections import Counter

import openpyxl

MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto",
         "Septiembre", "Octubre", "Noviembre", "Diciembre"]
DIR_DATOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datos")
SERIE_POR_DEFECTO = os.path.join(DIR_DATOS, "ipc_dane_2003_2026.csv")


def leer_dane_xlsx(ruta):
    wb = openpyxl.load_workbook(ruta, data_only=True, read_only=True)
    ws = wb.worksheets[0]
    filas = [list(r) for r in ws.iter_rows(values_only=True)]
    idx = [i for i, r in enumerate(filas) if r and r[0] == "Mes"]
    if not idx:
        raise ValueError("No se encontró la fila de encabezado 'Mes' en el archivo del DANE")
    h = idx[0]
    years = [(j, y) for j, y in enumerate(filas[h]) if isinstance(y, int)]
    datos = {}
    for r in filas[h + 1:h + 13]:
        mes = r[0]
        if mes not in MESES:
            raise ValueError(f"Nombre de mes no reconocido: {mes!r}")
        for j, y in years:
            v = r[j] if j < len(r) else None
            if v is None:
                continue
            if not isinstance(v, (int, float)):
                raise ValueError(f"Valor no numérico en {y}-{mes}: {v!r}")
            datos[(y, MESES.index(mes) + 1)] = float(v)
    return datos


def validar_serie(datos):
    """Errores que impiden usar la serie. Devuelve lista de mensajes."""
    errores = []
    claves = sorted(datos)
    if not claves:
        return ["La serie está vacía"]
    for (y1, m1), (y2, m2) in zip(claves, claves[1:]):
        if (y2, m2) != (y1 + (m1 == 12), 1 if m1 == 12 else m1 + 1):
            errores.append(f"Mes faltante entre {y1}-{m1:02d} y {y2}-{m2:02d}")
    # Valores idénticos en meses consecutivos durante 3 o más meses: sospecha de relleno.
    run = 1
    for a, b in zip(claves, claves[1:]):
        run = run + 1 if datos[a] == datos[b] else 1
        if run == 3:
            errores.append(f"Valor repetido en 3 meses seguidos hasta {b[0]}-{b[1]:02d}")
    return errores


def escribir_csv(datos, salida, fuente):
    os.makedirs(os.path.dirname(os.path.abspath(salida)), exist_ok=True)
    with open(salida, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["anio", "mes_num", "mes", "ipc_total", "fuente"])
        for (y, m) in sorted(datos):
            w.writerow([y, m, MESES[m - 1], datos[(y, m)], fuente])


def leer_csv(ruta):
    datos = {}
    with open(ruta, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            datos[(int(r["anio"]), int(r["mes_num"]))] = float(r["ipc_total"])
    return datos


def leer_plantilla_ipc(ruta):
    wb = openpyxl.load_workbook(ruta, keep_vba=False, read_only=True)
    if "IPC" not in wb.sheetnames:
        return None
    ws = wb["IPC"]
    datos = {}
    for r in ws.iter_rows(min_row=2, values_only=True):
        clave = r[0]
        if isinstance(clave, str) and re.fullmatch(r"\d{4}-\d{2}", clave) and isinstance(r[1], (int, float)):
            y, m = clave.split("-")
            datos[(int(y), int(m))] = float(r[1])
        elif isinstance(clave, str) and re.fullmatch(r"\d{4}-\d{2}", clave):
            datos.setdefault(("vacio", clave), None)
    return datos


def revisar_formulas(ruta):
    """Hallazgos estructurales: tasa escrita a mano, búsquedas aproximadas y macros con valores fijos."""
    hallazgos = {"tasa_mensual_escrita_a_mano": [], "busqueda_aproximada_LOOKUP": 0, "macros": []}
    wb = openpyxl.load_workbook(ruta, keep_vba=False)
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                v = c.value
                if isinstance(v, str) and v.startswith("="):
                    if "0.004867" in v:
                        hallazgos["tasa_mensual_escrita_a_mano"].append(f"{ws.title}!{c.coordinate}")
                    if "LOOKUP(" in v.upper():
                        hallazgos["busqueda_aproximada_LOOKUP"] += 1
    try:
        from oletools.olevba import VBA_Parser
        vp = VBA_Parser(ruta)
        for (_, _, nombre, codigo) in vp.extract_macros():
            m = re.findall(r"=\s*(\d{6,})", codigo or "")
            if m:
                hallazgos["macros"].append(f"{nombre}: valor fijo {sorted(set(m))[:3]}")
        vp.close()
    except ImportError:
        hallazgos["macros"].append("oletools no instalado: no se revisó VBA")
    return hallazgos


def auditar(ruta, serie):
    tpl_raw = leer_plantilla_ipc(ruta)
    estructura = revisar_formulas(ruta)
    if tpl_raw is None:
        return {"archivo": os.path.basename(ruta), "hoja_IPC": "NO EXISTE: la plantilla no tiene IPC interno y debe enlazarse a la serie oficial", "estructura": estructura}
    tpl = {k: v for k, v in tpl_raw.items() if not isinstance(k[0], str)}
    vacios = sorted(k[1] for k in tpl_raw if isinstance(k, tuple) and k[0] == "vacio")
    ultimo_oficial = max(serie)
    diferencias = [(f"{y}-{m:02d}", tpl[(y, m)], serie[(y, m)])
                   for (y, m) in sorted(tpl) if (y, m) in serie and abs(tpl[(y, m)] - serie[(y, m)]) > 0.005]
    repetidos = []
    claves = sorted(tpl)
    for a, b in zip(claves, claves[1:]):
        if tpl[a] == tpl[b] and b > ultimo_oficial:
            repetidos.append(f"{b[0]}-{b[1]:02d}")
    faltan_oficiales = [f"{y}-{m:02d}" for (y, m) in sorted(serie)
                        if (y, m) not in tpl and (y, m) <= ultimo_oficial]
    posteriores = [k for k in tpl if k > ultimo_oficial]
    return {
        "archivo": os.path.basename(ruta),
        "meses_plantilla": len(tpl),
        "ultimo_oficial": f"{ultimo_oficial[0]}-{ultimo_oficial[1]:02d}",
        "diferencias_con_dane": diferencias,
        "valores_sin_respaldo_oficial": repetidos,
        "vacios_despues_de_ultimo_oficial": vacios,
        "meses_oficiales_no_presentes": faltan_oficiales,
        "meses_con_valor_posterior_sin_fuente": [f"{y}-{m:02d}" for (y, m) in posteriores],
        "estructura": estructura,
    }


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    pi = sub.add_parser("importar")
    pi.add_argument("archivo")
    pi.add_argument("--salida", default=SERIE_POR_DEFECTO)
    pa = sub.add_parser("auditar")
    pa.add_argument("plantillas", nargs="+")
    pa.add_argument("--serie", default=SERIE_POR_DEFECTO)
    args = p.parse_args(argv)

    if args.cmd == "importar":
        datos = leer_dane_xlsx(args.archivo)
        errores = validar_serie(datos)
        if errores:
            print("SERIE NO VÁLIDA:")
            for e in errores:
                print(" -", e)
            return 2
        ultimo = max(datos)
        escribir_csv(datos, args.salida, f"DANE, archivo {os.path.basename(args.archivo)}")
        print(f"Serie válida: {len(datos)} meses, de {min(datos)[0]}-{min(datos)[1]:02d} a {ultimo[0]}-{ultimo[1]:02d}. Escrita en {args.salida}")
        return 0

    serie = leer_csv(args.serie)
    for ruta in args.plantillas:
        r = auditar(ruta, serie)
        print("=" * 70)
        for k, v in r.items():
            print(f"{k}: {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
