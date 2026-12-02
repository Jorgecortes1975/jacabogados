#!/usr/bin/env python3
"""Cálculos laborales y civiles de fase 1. Sin normas ni tasas embebidas.

Todo parámetro jurídico (tope de días, tasa técnica, tabla de mortalidad, porcentaje de
alimentos, salario mínimo) entra como argumento explícito. Cada resultado indica qué
parámetros se usaron y su estado de verificación.

Dinero: Decimal con dos decimales. Tiempo: días calendario (date).
"""
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")
TREINTA = Decimal("30")


def _m(x):
    return Decimal(x).quantize(CENT, rounding=ROUND_HALF_UP)


def salario_diario(salario_mensual):
    """Salario diario comercial: salario mensual / 30, SIN redondear (el redondeo se hace solo en el resultado final).
    Criterio a confirmar en la providencia."""
    return Decimal(salario_mensual) / TREINTA


def dias_entre(inicio, fin):
    """Días calendario entre dos fechas, excluyendo el día inicial e incluyendo el final."""
    d = (fin - inicio).days
    if d < 0:
        raise ValueError("La fecha final es anterior a la inicial")
    return d


def indemnizacion_moratoria_art65(salario_mensual, fecha_terminacion, fecha_pago,
                                  tope_dias=None):
    """Indemnización por mora en el pago de salarios y prestaciones (art. 65 CST).

    Regla base: un día de salario por cada día de retardo.
    tope_dias: límite temporal. Por defecto None: NO SE APLICA TOPE. Debe fijarse con
    el texto vigente del art. 65 (modificado por la Ley 789 de 2002), que no fue verificado.
    Días: se cuentan desde el día siguiente a la terminación hasta la fecha de pago.
    """
    dias = dias_entre(fecha_terminacion, fecha_pago)
    dias_liquidados = dias if tope_dias is None else min(dias, tope_dias)
    sd = salario_diario(salario_mensual)
    return {
        "concepto": "Indemnización moratoria art. 65 CST",
        "salario_diario": _m(sd),
        "dias_de_retardo": dias,
        "dias_liquidados": dias_liquidados,
        "valor": _m(sd * dias_liquidados),
        "parametros": {"tope_dias": tope_dias, "base_salario": "mensual / 30"},
        "estado_verificacion": "PENDIENTE: texto vigente del art. 65 CST, tope temporal y criterio de días no verificados en fuente oficial.",
    }


def sancion_cesantias_ley50_num3(salario_mensual, fecha_pago, anio_causacion,
                                 fecha_limite=None):
    """Sanción por no consignar cesantías en el fondo (art. 99, num. 3, Ley 50 de 1990).

    Regla según fuentes secundarias: un día de salario por cada día de retardo, desde el
    15 de febrero del año siguiente al de causación. La fecha límite puede sobrescribirse.
    Prescripción no calculada: pendiente de revisión.
    """
    limite = fecha_limite or date(anio_causacion + 1, 2, 15)
    dias = dias_entre(limite, fecha_pago)
    sd = salario_diario(salario_mensual)
    return {
        "concepto": "Sanción por no consignar cesantías en el fondo, art. 99 num. 3 Ley 50 de 1990",
        "fecha_limite": limite,
        "salario_diario": _m(sd),
        "dias_de_retardo": dias,
        "valor": _m(sd * dias),
        "estado_verificacion": "PENDIENTE: texto oficial no leído. Prescripción no analizada.",
    }


def valor_presente_renta_mensual(renta_mensual, meses, tasa_mensual, crecimiento_mensual=0.0):
    """Valor presente de una renta mensual vencida durante n meses.

    Fórmula matemática: VP = R × [1 − ((1+g)/(1+i))^n] / (i − g), con i ≠ g.
    Si i = g: VP = R × n / (1 + i). tasa_mensual y crecimiento son tasas decimales (0.005 = 0,5 %).
    La tasa técnica o de descuento que aplique la jurisdicción no se fija aquí.
    """
    R = float(renta_mensual)
    n = int(meses)
    i = float(tasa_mensual)
    g = float(crecimiento_mensual)
    if n < 0:
        raise ValueError("El número de meses no puede ser negativo")
    if n == 0:
        vp = 0.0
    elif abs(i - g) < 1e-12:
        vp = R * n / (1 + i)
    else:
        vp = R * (1 - ((1 + g) / (1 + i)) ** n) / (i - g)
    return _m(Decimal(str(vp)))


def lucro_cesante_futuro(ingreso_mensual, meses_perdidos, tasa_descuento_mensual,
                         crecimiento_mensual=0.0):
    """Lucro cesante futuro: valor presente de la pérdida de ingresos futuros.

    Se trata de matemática financiera. El método que aplique la jurisdicción (tasa técnica,
    descuento de intereses, mortalidad) debe fijarse y verificarse en la providencia.
    """
    vp = valor_presente_renta_mensual(ingreso_mensual, meses_perdidos,
                                      tasa_descuento_mensual, crecimiento_mensual)
    return {
        "concepto": "Lucro cesante futuro (valor presente, matemática financiera)",
        "meses": meses_perdidos,
        "valor": vp,
        "parametros": {"tasa_descuento_mensual": tasa_descuento_mensual,
                       "crecimiento_mensual": crecimiento_mensual},
        "estado_verificacion": "PENDIENTE: método y tasa técnica no fijados por jurisprudencia verificada.",
    }


# ---------------------------------------------------------------------------
# DECISIÓN DE CONVERSIÓN DE TASAS (adoptada en esta versión)
#
# 1. Intereses sobre capital (créditos, mora, usura, bancario corriente): INTERÉS SIMPLE
#    con la TEA certificada como tasa anual: interés = capital × TEA × días / divisor.
#    No se divide la TEA entre 12 ni se usa la TNA = [(1+TEA)^(1/12)−1]×12 / 12, porque
#    ese método devuelve 5,84 % anual para una TEA de 6 % y subestima lo certificado.
#    La prohibición de capitalizar (arts. 1617 regla 3 C.C. y 886 C.Co., según el manual;
#    texto oficial pendiente) impide componer el interés año a año.
# 2. Actualización de rentas (lucro cesante vencido y futuro, indemnizaciones): i = (1+TEA)^(1/12)−1,
#    que es la tasa mensual efectiva equivalente a la TEA. Es descuento financiero de flujos
#    mensuales, no capitalización de una deuda.
# 3. Tasa diaria: solo para presentación; no se usa para liquidar intereses sobre capital.
# ---------------------------------------------------------------------------


def interes_credito_simple(capital, tea, dias, divisor=365):
    """Interés simple sobre capital con TEA como tasa anual (decisión 1)."""
    return _m(Decimal(str(capital)) * Decimal(str(tea)) * Decimal(dias) / Decimal(divisor))


def tasa_mensual_nominal_rechazada(tea):
    """Método del manual (TNA/12). NO se usa para liquidar: subestima la TEA certificada.
    Se conserva solo para demostrar la diferencia en las pruebas."""
    tna = ((1 + float(tea)) ** (1 / 12) - 1) * 12
    return tna / 12


def tasa_mensual_desde_efectiva_anual(tea):
    """Tasa efectiva mensual equivalente a una tasa efectiva anual: (1 + TEA)^(1/12) − 1.

    Manual de liquidación (Carlos Fernando Moreno B.), pág. 14-15: TNA = [(1+TEA)^(1/12) − 1] × 12.
    Concepto SFC 2006022407-002 (2006): una tasa efectiva anual no se divide entre 12; la conversión
    debe hacerse por la fórmula exponencial. Para TEA = 6 % devuelve 0,4867 % mensual.
    """
    return (1 + float(tea)) ** (1 / 12) - 1


TASA_INTERES_JUDICIAL_EA = 0.06   # Art. 2232 C.C., según el manual citado; texto oficial no verificado


def lucro_cesante_vencido(ingreso_mensual, meses_vencidos, tasa_mensual=None,
                          crecimiento_mensual=0.0):
    """Indemnización vencida (consolidada): S = Ra × [(1+i)^n − 1] / i.

    Fórmula del manual (pág. 41), con i = interés judicial mensual equivalente al 6 % EA
    (Art. 2232 C.C., según el manual). Si i = 0, la suma tiende a Ra × n.
    Con crecimiento g > 0 se usa la suma exacta Σ Ra(1+g)^(k−1)(1+i)^(n−k) equivalente a capitalizar.
    """
    i = tasa_mensual_desde_efectiva_anual(TASA_INTERES_JUDICIAL_EA) if tasa_mensual is None else float(tasa_mensual)
    R = float(ingreso_mensual)
    n = int(meses_vencidos)
    if n < 0:
        raise ValueError("Los meses no pueden ser negativos")
    g = float(crecimiento_mensual)
    if abs(g) < 1e-12:
        valor = R * n if i == 0 else R * ((1 + i) ** n - 1) / i
    else:
        valor = sum(R * (1 + g) ** (k - 1) * (1 + i) ** (n - k) for k in range(1, n + 1))
    return {
        "concepto": "Lucro cesante vencido (consolidado), fórmula del manual",
        "meses": n,
        "tasa_mensual_judicial": i,
        "valor": _m(Decimal(str(valor))),
        "estado_verificacion": "PENDIENTE: fórmula tomada del manual; interés judicial (art. 2232 C.C.) no verificado en texto oficial.",
    }


def lucro_cesante_pasado(ingreso_mensual, meses_transcurridos, factor_actualizacion=1.0):
    """Lucro cesante consolidado (pasado) sin intereses: ingreso × meses × factor.

    factor_actualizacion: razón de índice (por ejemplo IPC final / IPC inicial) si se decide
    actualizar. Por defecto 1. Los intereses sobre lo consolidado no se calculan aquí.
    """
    if meses_transcurridos < 0:
        raise ValueError("Los meses no pueden ser negativos")
    base = Decimal(ingreso_mensual) * Decimal(meses_transcurridos)
    valor = _m(base * Decimal(str(factor_actualizacion)))
    return {
        "concepto": "Lucro cesante consolidado (pasado), sin intereses",
        "valor": valor,
        "parametros": {"factor_actualizacion": factor_actualizacion},
        "estado_verificacion": "PENDIENTE: intereses y método de actualización a definir.",
    }


def cuota_alimentaria(ingreso_mensual, porcentaje, minimo_legal=None):
    """Cuota de alimentos como porcentaje del ingreso, con piso opcional.

    porcentaje: fracción decimal (0.25 = 25 %). No se fija aquí el porcentaje legal:
    es un parámetro que el abogado debe justificar con la providencia y el texto vigente
    (arts. 411, 413 y 419 C.C.; arts. 129 y 130 Ley 1098 de 2006, no verificados).
    minimo_legal: piso que el juez decida; None = sin piso.
    """
    base = Decimal(ingreso_mensual)
    calculo = _m(base * Decimal(str(porcentaje)))
    cuota = calculo if minimo_legal is None else max(calculo, _m(minimo_legal))
    return {
        "concepto": "Cuota alimentaria como porcentaje de ingresos",
        "calculo_porcentaje": calculo,
        "piso_aplicado": minimo_legal,
        "valor": cuota,
        "parametros": {"porcentaje": porcentaje},
        "estado_verificacion": "PENDIENTE: porcentaje y criterio de tasación no verificados en el texto oficial.",
    }


if __name__ == "__main__":
    print(indemnizacion_moratoria_art65(900000, date(2024, 1, 31), date(2024, 5, 9)))
    print(sancion_cesantias_ley50_num3(1000000, date(2025, 3, 1), 2024))
    print(lucro_cesante_futuro(1000000, 12, 0.005))
    print(cuota_alimentaria(2000000, 0.25, 500000))
