#!/usr/bin/env python3
"""Cálculos laborales de las plantillas L1 a L5 (comprobante de nómina, prestaciones, horas extras,
indemnización por despido y salarios dejados de percibir con IPC).

Parámetros legales (salario mínimo, auxilio de transporte, jornada, factores de recargo) entran como
argumentos. Ninguno se fija en el código. Estado de verificación en cada función.

Convención de días: 30/360 comercial (día 31 se toma como 30), la misma de las plantillas.
"""
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")


def _m(x):
    return Decimal(x).quantize(CENT, rounding=ROUND_HALF_UP)


def dias_360(inicio, fin):
    """Días 30/360 entre dos fechas, inclusivo de la fecha final (convención de las plantillas)."""
    d1 = min(inicio.day, 30)
    d2 = min(fin.day, 30)
    dias = (fin.year - inicio.year) * 360 + (fin.month - inicio.month) * 30 + (d2 - d1 + 1)
    if dias < 0:
        raise ValueError("La fecha final es anterior a la inicial")
    return dias


# ---------------------------------------------------------------- L1 comprobante de nómina
def comprobante_nomina(salario_mensual, dias_pagados, auxilio_transporte_mensual,
                       pct_salud=Decimal("0.04"), pct_pension=Decimal("0.04")):
    """Devengados y deducciones del empleado (L1).

    Verificado en la plantilla: salud y pensión del trabajador al 4 % sobre el salario proporcional.
    Pendiente: IBC mínimo (1 SMMLV) y máximo (25 SMMLV) no se aplican aquí; el auxilio de transporte
    solo procede si el salario no supera 2 SMMLV (verificar con el decreto del año).
    """
    sal = _m(Decimal(salario_mensual) / 30 * dias_pagados)
    aux = _m(Decimal(auxilio_transporte_mensual) / 30 * dias_pagados)
    salud = _m(Decimal(salario_mensual) / 30 * dias_pagados * Decimal(pct_salud))
    pension = _m(Decimal(salario_mensual) / 30 * dias_pagados * Decimal(pct_pension))
    devengado = sal + aux
    deducciones = salud + pension
    return {
        "salario": sal, "auxilio_transporte": aux, "devengado": devengado,
        "salud": salud, "pension": pension, "deducciones": deducciones,
        "neto": _m(devengado - deducciones),
        "estado_verificacion": "PENDIENTE: IBC mínimo/máximo y condición del auxilio de transporte.",
    }


# ---------------------------------------------------------------- L2 prestaciones sociales
def prestaciones(salario_mensual, auxilio_transporte_mensual, inicio, fin, pct_intereses=Decimal("0.12")):
    """Cesantías, intereses, prima y vacaciones de un periodo (L2).

    Cesantías y prima: (salario + auxilio) × días / 360.
    Intereses a cesantías: cesantías × días × 12 % / 360 (Ley 52 de 1975; verificar texto).
    Vacaciones: solo salario (sin auxilio) × días / 720 (15 días por año).
    """
    dias = dias_360(inicio, fin)
    base = Decimal(salario_mensual) + Decimal(auxilio_transporte_mensual)
    cesantias = _m(base * dias / 360)
    intereses = _m(cesantias * dias * Decimal(pct_intereses) / 360)
    prima = _m(base * dias / 360)
    vacaciones = _m(Decimal(salario_mensual) * dias / 720)
    return {
        "dias": dias, "cesantias": cesantias, "intereses_cesantias": intereses,
        "prima": prima, "vacaciones": vacaciones,
        "total": _m(cesantias + intereses + prima + vacaciones),
        "estado_verificacion": "Fórmulas de la plantilla. Texto de Ley 52/1975 y CST 186, 249, 306 pendiente de confirmar en fuente oficial.",
    }


# ---------------------------------------------------------------- L3 horas extras y recargos
# Fuentes verificadas en texto oficial (2 de diciembre de 2026):
#  - CST art. 168 (leyes.co, vigente con modificaciones, actualizado 01/12/2026): nocturno 35 %,
#    extra diurno 25 %, extra nocturno 75 %.
#  - Ley 2466 de 2025, art. 14 (Gestor Normativo, Función Pública): recargo dominical y festivo del
#    100 %; parágrafo transitorio: 80 % desde 1/07/2025, 90 % desde 1/07/2026, 100 % desde 1/07/2027;
#    el empleador puede aplicar el 100 % desde la entrada en vigencia.
#  - Ley 2101 de 2021, arts. 2 y 3 (Gestor Normativo): jornada máxima de 42 horas semanales; calendario
#    de reducción 47 h (2023), 46 h (2024), 44 h (2025), 42 h (2026).
# Pendiente de validación jurisprudencial: acumulación del recargo dominical con la hora extra (la
# plantilla suma ambos). La regla de exclusividad del art. 168 no regula esa acumulación.
RECARGO_NOCTURNO = Decimal("0.35")
EXTRA_DIURNA = Decimal("0.25")
EXTRA_NOCTURNA = Decimal("0.75")


def jornada_maxima_semanal(fecha):
    """Jornada máxima semanal vigente en una fecha (Ley 2101 de 2021, arts. 2 y 3)."""
    if fecha >= date(2026, 7, 15):
        return 42
    if fecha >= date(2025, 7, 15):
        return 44
    if fecha >= date(2024, 7, 15):
        return 46
    if fecha >= date(2023, 7, 15):
        return 47
    return 48


def recargo_dominical_festivo(fecha, empleador_aplica_100=False):
    """Recargo dominical y festivo vigente (Ley 2466 de 2025, art. 14, parágrafo transitorio)."""
    if empleador_aplica_100 or fecha >= date(2027, 7, 1):
        return Decimal("1.00")
    if fecha >= date(2026, 7, 1):
        return Decimal("0.90")
    if fecha >= date(2025, 7, 1):
        return Decimal("0.80")
    return Decimal("0.75")  # antes de 1/07/2025: recargo de la plantilla original (CST art. 179 previo)


def factores_horas(recargo_dom_fes):
    """Factores por hora según el recargo dominical y festivo que se aplique."""
    r = Decimal(recargo_dom_fes)
    return {
        "extra_diurna": 1 + EXTRA_DIURNA,
        "extra_nocturna": 1 + EXTRA_NOCTURNA,
        "recargo_nocturno": RECARGO_NOCTURNO,
        "extra_festiva_diurna": 1 + r + EXTRA_DIURNA,
        "extra_festiva_nocturna": 1 + r + EXTRA_NOCTURNA,
        "recargo_festivo_diurno": r,
        "recargo_festivo_nocturno": r + RECARGO_NOCTURNO,
    }


def horas_extras(salario_mensual, horas_mes, cantidades, recargo_dom_fes=Decimal("0.90")):
    """Valor de horas extras y recargos (L3).

    horas_mes: divisor de horas mensuales. Con jornada de 42 h, la convención 42 × 30 / 7 da 180;
    es una convención de cálculo, no un mandato legal: el usuario debe confirmarla.
    recargo_dom_fes: 0,90 (etapa de 2026) o 1,00 (100 % desde la entrada en vigencia o desde 2027).
    """
    if not horas_mes or horas_mes <= 0:
        raise ValueError("El número de horas mensuales debe ser positivo")
    factores = factores_horas(recargo_dom_fes)
    valor_hora = Decimal(salario_mensual) / Decimal(horas_mes)
    detalle = {}
    total = Decimal("0")
    for concepto, horas in cantidades.items():
        if concepto not in factores:
            raise ValueError(f"Concepto no reconocido: {concepto}")
        v = _m(valor_hora * factores[concepto] * Decimal(horas))
        detalle[concepto] = v
        total += v
    return {"valor_hora": _m(valor_hora), "factores": factores, "detalle": detalle, "total": _m(total),
            "estado_verificacion": ("Validado: CST art. 168; Ley 2466 de 2025 art. 14. Pendiente: acumulación "
                                    "del recargo dominical con la hora extra y convención de horas mensuales.")}


# ---------------------------------------------------------------- L4 indemnización por despido
def indemnizacion_despido(salario_mensual, inicio, fin, regimen="ley789"):
    """Indemnización por despido sin justa causa (L4).

    ley789: 30 días el primer año y 20 días por cada año adicional, con fracción proporcional.
    pre1993: 45 días el primer año y 15 días por cada año adicional (contratos anteriores al 27/12/1992,
    según la plantilla y el artículo 6 de la Ley 50 de 1990; verificar).
    Solo para contrato indefinido con salario inferior a 10 SMMLV; el tope no se aplica aquí.
    """
    dias = dias_360(inicio, fin)
    if dias < 360:
        raise ValueError("Esta función calcula periodos de más de un año; el caso de un año o menos usa otra regla")
    anios = Decimal(dias) / 360
    diario = Decimal(salario_mensual) / 30
    if regimen == "ley789":
        primer, adicional = Decimal(30), Decimal(20)
    elif regimen == "pre1993":
        primer, adicional = Decimal(45), Decimal(15)
    else:
        raise ValueError("Régimen no reconocido")
    total = diario * primer + diario * adicional * (anios - 1)
    return {"anios": _m(anios), "dias_primer_anio": primer, "dias_adicionales": _m(adicional * (anios - 1)),
            "valor": _m(total),
            "estado_verificacion": "Fórmula de la plantilla L4. Texto del art. 64 CST (Ley 789 de 2002) y art. 6 Ley 50 de 1990 pendiente de confirmar."}


# ---------------------------------------------------------------- L5 salarios dejados de percibir con IPC
def salario_indexado_anual(salario_base, incrementos):
    """Aplica incrementos anuales (proporción, por ejemplo 0,0512) en orden cronológico.

    incrementos: dict año -> incremento anual de precios. Devuelve dict año -> salario del año.
    Los incrementos se toman de la serie del DANE (diciembre a diciembre), validada para 2021 a 2025.
    """
    salario = Decimal(salario_base)
    resultado = {}
    for anio in sorted(incrementos):
        salario = _m(salario * (1 + Decimal(str(incrementos[anio]))))
        resultado[anio] = salario
    return resultado


def prestaciones_indexadas(salario_anual, anios=1):
    """Cesantías, prima, intereses y vacaciones de un año con salario indexado (L5).

    Cesantías y prima: salario anual / 12 por mes; intereses: 12 % de las cesantías; vacaciones: salario anual / 24.
    """
    cesantias = _m(Decimal(salario_anual) / 12 * anios)
    intereses = _m(cesantias * Decimal("0.12"))
    prima = cesantias
    vacaciones = _m(prima / 2)
    return {"cesantias": cesantias, "intereses_cesantias": intereses, "prima": prima, "vacaciones": vacaciones,
            "estado_verificacion": "Fórmulas de la plantilla L5 (intereses = 12 % de cesantías, como el sistema mensual de la plantilla)."}


# ---------------------------------------------------------------- L6 y L7 contrato realidad privado
def contrato_realidad_privado(periodos):
    """Prestaciones indexadas de un contrato realidad del sector privado (L7).

    periodos: lista de dicts con salario_mensual, meses, ipc_inicial, ipc_final (índices del DANE del
    año). Cada año usa su propio salario; la plantilla L7 tenía un error en la fila del año 2 (usaba el
    salario del año anterior), que aquí no ocurre.

    Cesantías y prima: salario/12 por mes. Intereses: 12 % anual de las cesantías indexadas (meses/100).
    Vacaciones: prima/2. Aportes del empleador: salud 8,5 % y pensión 12 % sobre el salario indexado.
    Estado: fórmulas de la plantilla; pendiente verificar la convención de índices (diciembre del año anterior).
    """
    filas = []
    totales = {"cesantias": Decimal("0"), "intereses": Decimal("0"), "prima": Decimal("0"),
               "vacaciones": Decimal("0"), "aporte_salud": Decimal("0"), "aporte_pension": Decimal("0")}
    for p in periodos:
        sal = Decimal(p["salario_mensual"])
        meses = int(p["meses"])
        factor = Decimal(str(p["ipc_final"])) / Decimal(str(p["ipc_inicial"]))
        total_anual = sal * meses
        ces = sal / 12 * meses
        ces_ix = ces * factor
        interes = ces_ix * meses / 100
        prima = ces
        prima_ix = prima * factor
        vac = prima / 2
        vac_ix = vac * factor
        salud = total_anual * factor * Decimal("0.085")
        pension = total_anual * factor * Decimal("0.12")
        fila = {"cesantias_indexadas": _m(ces_ix), "intereses_indexados": _m(interes),
                "prima_indexada": _m(prima_ix), "vacaciones_indexadas": _m(vac_ix),
                "aporte_salud": _m(salud), "aporte_pension": _m(pension)}
        filas.append(fila)
        totales["cesantias"] += ces_ix
        totales["intereses"] += interes
        totales["prima"] += prima_ix
        totales["vacaciones"] += vac_ix
        totales["aporte_salud"] += salud
        totales["aporte_pension"] += pension
    return {"filas": filas, "totales": {k: _m(v) for k, v in totales.items()},
            "estado_verificacion": "Fórmulas de la plantilla L7; convención de índices pendiente de confirmación."}


if __name__ == "__main__":
    print(comprobante_nomina(2000000, 30, 200000))
    print(prestaciones(1000000, 0, date(2026, 1, 1), date(2026, 12, 31)))
    print(indemnizacion_despido(2000000, date(2020, 1, 1), date(2023, 7, 1)))
