#!/usr/bin/env python3
"""Motor de intereses de la familia de plantillas i1 a i13.

Dos métodos, ambos explícitos:

METODO_ADOPTADO  (decisión de conversión, recomendada):
    interés = capital × TEA × días / divisor
    TEA = tasa efectiva anual certificada (o pactada) en fracción decimal.
    Mora = 1,5 × IBC certificado (tope de usura), también efectiva anual.

METODO_PLANTILLA (replica la macro de las plantillas, alternativa etiquetada):
    tasa mensual = TNA / 12, con TNA = ((TEA+1)^0,08333 − 1) × 12
    interés = capital × tasa mensual / 30 × días
    Se conserva solo para comparar y para liquidar cuando el juzgado lo exija.

Sin fuentes externas: las tasas entran como argumentos o desde un CSV validado.
"""
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

METODO_ADOPTADO = "adoptado: TEA x dias / divisor"
METODO_PLANTILLA = "plantilla: TNA/12 por mes, base 30 (alternativa)"
FACTOR_USURA = Decimal("1.5")
EXPONENTE_PLANTILLA = 0.08333   # exponente usado en las hojas de las plantillas


def _m(x):
    return Decimal(x).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def tna_plantilla(tea):
    """TNA como la calcula la hoja de las plantillas (exponente 0,08333)."""
    return ((1 + float(tea)) ** EXPONENTE_PLANTILLA - 1) * 12


def interes_adoptado(capital, tea, dias, divisor=365):
    return _m(Decimal(str(capital)) * Decimal(str(tea)) * Decimal(dias) / Decimal(divisor))


def interes_plantilla(capital, tea, dias):
    """Replica calculoIntereses(capital, tasa, dias) de la macro con tasa = TNA / 12."""
    tasa_mensual_pct = tna_plantilla(tea) / 12 * 100   # en %, como en la hoja
    return _m(Decimal(str(capital)) * Decimal(str(tasa_mensual_pct)) / 100 / 30 * Decimal(dias))


def tope_usura(ibc):
    """Tope de usura y tasa de mora de referencia: 1,5 × IBC (efectiva anual)."""
    return float(Decimal(str(ibc)) * FACTOR_USURA)


def liquidar_tramos(capital, tramos, metodo=METODO_ADOPTADO, divisor=365):
    """tramos: lista de (fecha_inicio, fecha_fin_inclusive, tea).

    Sin abonos ni capitalización: el interés de cada tramo se suma al total. Los tramos no
    se solapan; si lo hacen, se rechaza.
    """
    total = Decimal("0")
    previo = None
    detalle = []
    for ini, fin, tea in tramos:
        if fin < ini:
            raise ValueError(f"Tramo invertido: {ini} > {fin}")
        if previo and ini <= previo:
            raise ValueError(f"Tramo solapado en {ini}")
        previo = fin
        dias = (fin - ini).days + 1
        if metodo == METODO_ADOPTADO:
            i = interes_adoptado(capital, tea, dias, divisor)
        else:
            i = interes_plantilla(capital, tea, dias)
        detalle.append((ini, fin, dias, tea, i))
        total += i
    return _m(total), detalle


if __name__ == "__main__":
    tramo = [(date(2026, 1, 1), date(2026, 9, 30), 0.1949)]
    print(liquidar_tramos(10_000_000, tramo, METODO_ADOPTADO)[0])
    print(liquidar_tramos(10_000_000, tramo, METODO_PLANTILLA)[0])
