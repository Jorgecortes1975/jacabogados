#!/usr/bin/env python3
"""Referencia en Python para las plantillas pensionales reconstruidas sin macros.

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

Sirve para verificar los libros .xlsm/.xlsx: cada libro debe reproducir estos resultados con
los mismos insumos. No contiene parámetros no verificados: todo parámetro entra como argumento.

Parámetros verificados en texto oficial (ver casos/fuentes_verificadas.md):
  Ley 797 de 2003, art. 10: r = 65,50 − 0,50 s; +1,5 % por cada 50 semanas adicionales;
  tope de 80 % del IBL. Ley 100 de 1993, art. 21: IBL de 10 años actualizado con IPC.
Pendientes (no fijados aquí): umbral de aplicación de r = 65,5 − 0,5 s (texto completo del
art. 10), semanas mínimas (1.300 según la plantilla; art. 9 Ley 797 pendiente de lectura).
"""
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

SEMANAS_MINIMAS_PLANTILLA = 1300   # pendiente de verificación en texto del art. 9 de la Ley 797
BASE_TASA = Decimal("65.5")
PENDIENTE_TASA = Decimal("0.5")
BLOQUE_SEMANAS = 50
INCREMENTO_BLOQUE = Decimal("1.5")
TOPE_TASA = Decimal("80")


def _m(x, q="0.01"):
    return Decimal(x).quantize(Decimal(q), rounding=ROUND_HALF_UP)


def tasa_reemplazo_ley797(ibl, smlmv, semanas, semanas_minimas=SEMANAS_MINIMAS_PLANTILLA):
    """Tasa de reemplazo (%) y mesada, según la fórmula de la Ley 797 de 2003, art. 10."""
    ibl = Decimal(str(ibl))
    smlmv = Decimal(str(smlmv))
    if smlmv <= 0:
        raise ValueError("El salario mínimo del año debe ser mayor que cero")
    if ibl < 0 or int(semanas) < 0:
        raise ValueError("El IBL y las semanas no pueden ser negativos")
    s = ibl / smlmv
    base = BASE_TASA - PENDIENTE_TASA * s
    extra = max(0, int(semanas) - semanas_minimas)
    bloques = extra // BLOQUE_SEMANAS
    incremento = INCREMENTO_BLOQUE * bloques
    tasa_bruta = base + incremento
    tasa = min(TOPE_TASA, max(Decimal("0"), tasa_bruta))
    mesada = _m(ibl * tasa / 100)
    minimo_aplicado = mesada < smlmv
    return {
        "s": _m(s, "0.0001"),
        "tasa_base": _m(base, "0.0001"),
        "bloques_50_semanas": bloques,
        "incremento": _m(incremento, "0.0001"),
        "tasa_pct": _m(tasa, "0.0001"),
        "mesada": _m(max(mesada, smlmv)),
        "pension_minima_aplicada": minimo_aplicado,
        "cumple_semanas_minimas": int(semanas) >= semanas_minimas,
    }


def _ventana_inicio(fecha_fin, anios):
    """Primer día de la ventana: fecha_fin menos `anios` años, más un día (EDATE(fin,-12·anios)+1)."""
    try:
        base = fecha_fin.replace(year=fecha_fin.year - anios)
    except ValueError:  # 29 de febrero
        base = fecha_fin.replace(year=fecha_fin.year - anios, day=28)
    return date.fromordinal(base.toordinal() + 1)


def ibl_promedio(periodos, fecha_fin, ipc, anios=10):
    """IBL promedio actualizado con IPC (Ley 100 de 1993, art. 21).

    periodos: lista de (fecha_inicio, fecha_fin_periodo, ibc_mensual).
    ipc: dict {(año, mes): índice}. IPC final = índice del mes de fecha_fin.
    anios: ventana en años (10); None = todo el tiempo cotizado (invalidez o sobrevivencia).
    Cada periodo se actualiza con IPC final / IPC del mes de inicio del periodo y se pondera
    por los días que caen dentro de la ventana.
    """
    ipc_final = Decimal(str(ipc[(fecha_fin.year, fecha_fin.month)]))
    if anios is None:
        ventana_ini = min(p[0] for p in periodos)
    else:
        ventana_ini = _ventana_inicio(fecha_fin, anios)
    total_pond = Decimal("0")
    total_dias = 0
    filas = []
    for ini, fin, ibc in periodos:
        if fin < ini:
            raise ValueError(f"Periodo invertido: {ini} > {fin}")
        ini_ef = max(ini, ventana_ini)
        fin_ef = min(fin, fecha_fin)
        dias = max(0, (fin_ef - ini_ef).days + 1)
        if dias == 0:
            filas.append((ini, fin, 0, None))
            continue
        ipc_ini = Decimal(str(ipc[(ini.year, ini.month)]))
        actualizado = Decimal(str(ibc)) * ipc_final / ipc_ini
        total_pond += actualizado * dias
        total_dias += dias
        filas.append((ini, fin, dias, actualizado))
    if total_dias == 0:
        raise ValueError("Ningún periodo cae dentro de la ventana")
    return {
        "ibl": _m(total_pond / total_dias),
        "dias_en_ventana": total_dias,
        "ventana_inicio": ventana_ini,
        "filas": filas,
    }


def indemnizacion_sustitutiva(ibl_semanal, cotizaciones, edad_cumplida, declara_imposibilidad):
    """Indemnización sustitutiva de la pensión de vejez (Ley 100 de 1993, art. 37).

    Texto verificado en la fuente oficial del Senado (ver casos/fuentes_verificadas.md, ítem 21):
    salario base de liquidación promedio semanal × semanas cotizadas, con aplicación del
    promedio ponderado de los porcentajes sobre los que cotizó el afiliado.

    Supuesto de implementación (PENDIENTE de cotejo con la plantilla P6 original): el promedio
    se pondera por semanas de cada porcentaje.

    cotizaciones: lista de pares (semanas, porcentaje) con porcentaje en %, p. ej. [(120, 16), (40, 10)].
    No valida la condición de semanas mínimas: esa comparación depende del régimen aplicable
    y se deja al abogado (PENDIENTE DE VERIFICACIÓN).
    """
    ibl_semanal = Decimal(str(ibl_semanal))
    if ibl_semanal < 0:
        raise ValueError("El IBL semanal no puede ser negativo")
    if not cotizaciones:
        raise ValueError("Se requiere al menos un periodo de cotización")
    semanas_total = Decimal(0)
    suma_ponderada = Decimal(0)
    for semanas, pct in cotizaciones:
        s, p = Decimal(str(semanas)), Decimal(str(pct))
        if s < 0 or p < 0 or p > 100:
            raise ValueError("Semanas y porcentajes deben ser no negativos y el porcentaje no mayor a 100")
        semanas_total += s
        suma_ponderada += s * p
    if semanas_total <= 0:
        raise ValueError("Las semanas cotizadas deben ser mayores que cero")
    pct_ponderado = suma_ponderada / semanas_total
    valor = ibl_semanal * semanas_total * pct_ponderado / Decimal(100)
    return {
        "semanas_total": int(semanas_total),
        "porcentaje_ponderado_pct": _m(pct_ponderado, "0.0001"),
        "valor_indemnizacion": _m(valor),
        "edad_cumplida": bool(edad_cumplida),
        "declara_imposibilidad": bool(declara_imposibilidad),
        "condiciones_cumplidas": bool(edad_cumplida) and bool(declara_imposibilidad),
    }
