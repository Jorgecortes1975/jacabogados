#!/usr/bin/env python3
"""Replica la liquidación de la Sentencia de Segunda Instancia, Tribunal Superior de Medellín,
Sala Séptima de Decisión Laboral, 30/10/2026, radicado 050013105008202200355 01 (Diana Patricia
Gutiérrez Cárdenas c. Asistencia y Logística Prehospitalaria de Antioquia S.A.S. – Alpha Ambulancias).

Objetivo: comprobar que los métodos del módulo reproducen las cifras de la sentencia, y luego
calcular lo que la sentencia deja abierto hasta el corte pedido.

El método reproducido es el que se deduce de las cifras de la sentencia. No es una regla general
verificada en fuente oficial:
  1. Salario diario = total devengado / días laborados (no último salario / 30).
  2. Cesantías y prima = salario mensual (diario × 30) × días / 360, truncado a pesos.
  3. Vacaciones = salario mensual × días / 720, truncado a pesos.
  4. Intereses a cesantías = cesantías × días × 12 % / 360, truncado a pesos.
  5. Moratoria art. 65 CST = salario diario × 720 días (24 meses de 30 días), al peso más cercano.
  Redondeo: al peso más cercano; los intereses a cesantías se truncan sobre las cesantías ya redondeadas.
"""
import sys
import os
from datetime import date
from decimal import Decimal, ROUND_DOWN, ROUND_HALF_UP

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

INICIO = date(2020, 2, 25)
FIN = date(2020, 7, 2)
IBC = {"febrero": 272000, "marzo": 877803, "abril": 2000000,
       "mayo": 2000000, "junio": 1841600, "julio": 714000}
TOPE_MORATORIA_DIAS = 720           # 24 meses × 30 días, según la sentencia
FECHA_FIN_MORATORIA = date(2022, 7, 2)
TASA_INTERES_CESANTIAS = Decimal("0.12")
DIAS_PAGO_ANIO = 360


def _peso(x):
    """Redondeo al peso más cercano (convención observada en la sentencia)."""
    return Decimal(x).quantize(Decimal("1"), rounding=ROUND_HALF_UP)


def _truncar(x):
    """Truncado al peso (convención observada solo en intereses a cesantías)."""
    return Decimal(x).quantize(Decimal("1"), rounding=ROUND_DOWN)


def dias_excluyendo_inicial(inicio, fin):
    return (fin - inicio).days


def liquidar_periodo_sentencia(ibc_mensuales, inicio, fin):
    """Reproduce el método de la sentencia para un periodo de vinculación."""
    total = Decimal(sum(ibc_mensuales.values()))
    dias = Decimal(dias_excluyendo_inicial(inicio, fin))
    diario = total / dias                              # sin redondeo intermedio
    mensual = diario * 30
    cesantias = _peso(mensual * dias / 360)
    prima = _peso(mensual * dias / 360)            # misma base y periodo que cesantías
    vacaciones = _peso(mensual * dias / 720)
    intereses_ces = _truncar(cesantias * dias * TASA_INTERES_CESANTIAS / DIAS_PAGO_ANIO)
    sancion_intereses = intereses_ces                   # la sentencia fija la sanción igual a los intereses
    moratoria = _peso(diario * TOPE_MORATORIA_DIAS)
    return {
        "total_devengado": total,
        "dias": int(dias),
        "salario_diario": diario,
        "cesantias": cesantias,
        "intereses_cesantias": intereses_ces,
        "sancion_intereses_cesantias": sancion_intereses,
        "prima": prima,
        "vacaciones": vacaciones,
        "moratoria_art65": moratoria,
    }


SENTENCIA = {                     # cifras de la parte resolutiva (pág. 34-35)
    "cesantias": 642117, "intereses_cesantias": 27396,
    "sancion_intereses_cesantias": 27396, "prima": 642117,
    "vacaciones": 321058, "moratoria_art65": 43342892,
}


def interes_simple(capital, dias, tasa_anual, divisor=360):
    return capital * Decimal(str(tasa_anual)) * Decimal(dias) / Decimal(divisor)


def liquidacion_al_corte(corte):
    r = liquidar_periodo_sentencia(IBC, INICIO, FIN)
    dias_post = (corte - FECHA_FIN_MORATORIA).days if corte > FECHA_FIN_MORATORIA else 0
    base_post = r["cesantias"] + r["prima"]
    return {
        "resultado_periodo": r,
        "dias_post_2022": dias_post,
        "base_intereses_moratorios_post_2022": base_post,
        "principal_condenado": (r["cesantias"] + r["intereses_cesantias"] + r["sancion_intereses_cesantias"]
                                + r["prima"] + r["vacaciones"] + r["moratoria_art65"]),
        "estado": ("Intereses moratorios desde 03/07/2022 sobre cesantías y prima: PENDIENTE. La tasa "
                   "es la máxima de créditos de libre asignación certificada por la Superfinanciera, "
                   "mes a mes; no se ha cargado valor verificado. Indexación de intereses y vacaciones: "
                   "PENDIENTE de IPC del DANE. Costas: 1 SMLMV por demandada en segunda instancia, PENDIENTE "
                   "de SMLMV 2026. Cálculo actuarial de pensión (Decreto 1887 de 1994): NO CALCULADO."),
    }


def sensibilidad_intereses(base, dias, tasas=(0.04, 0.06, 0.08, 0.10, 0.12)):
    """Intereses simples sobre base × días/360 para varias tasas anuales (sensibilidad, no resultado)."""
    return {f"{t:.0%}": _peso(interes_simple(base, dias, t)) for t in tasas}


if __name__ == "__main__":
    corte = date(2026, 11, 30)
    res = liquidacion_al_corte(corte)
    r = res["resultado_periodo"]
    print("Días laborados:", r["dias"], "| Total devengado:", r["total_devengado"])
    print("Salario diario:", r["salario_diario"].quantize(Decimal("0.01")))
    for k in SENTENCIA:
        print(f"{k:30s} calculado={r[k]:>12,}  sentencia={SENTENCIA[k]:>12,}  dif={r[k]-SENTENCIA[k]}")
    print("Días desde 03/07/2022 hasta corte:", res["dias_post_2022"])
    print("Base intereses moratorios post 2022:", res["base_intereses_moratorios_post_2022"])
    print("Sensibilidad (tasa anual -> interés):", sensibilidad_intereses(res["base_intereses_moratorios_post_2022"], res["dias_post_2022"]))
    print("Principal condenado (sin intereses post 2022):", f"{res['principal_condenado']:,}")
    print(res["estado"])
