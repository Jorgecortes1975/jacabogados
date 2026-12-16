#!/usr/bin/env python3
"""Indemnización sustitutiva de la pensión de vejez por periodos (Ley 100 de 1993, art. 37).

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

Referencia en Python de la plantilla institucional ALIADO_PEN07_IndemnizacionSustitutiva (v1.0 y v1.1, mismas fórmulas).
Corrige los tres riesgos documentados en casos/auditoria_P6_indemnizacion_sustitutiva.md
(sección 3, hallazgos 1, 2 y 3). No modifica la función indemnizacion_sustitutiva de
calculos_pensionales.py, que se conserva como versión anterior (entrada por semanas).

Fuentes verificadas el 11 de diciembre de 2026 en el Gestor Normativo de Función Pública
(ver casos/fuentes_verificadas.md, ítems 23 a 27):
  Ley 100 de 1993, art. 37: salario base de liquidación promedio semanal × semanas cotizadas,
    con aplicación del promedio ponderado de los porcentajes sobre los cuales cotizó el afiliado.
  Ley 797 de 2003, art. 9, parágrafo 2: la semana cotizada es el periodo de siete días calendario.
  Ley 100 de 1993, art. 20 (texto original) y art. 151: tasa de 8 % (1994), 9 % (1995) y 10 %
    (desde 1996) para vejez, más 3,5 % para invalidez, sobrevivencia y administración; el
    sistema rige desde el 1 de abril de 1994.
  Ley 797 de 2003, art. 7 (art. 20 de la Ley 100 modificado): la tasa continúa en 13,5 %;
    +1 % desde 2004; +0,5 % desde 2005; +0,5 % en 2006.
  Decreto 4982 de 2007, art. 1: 16 % desde el 1 de enero de 2008.

Correcciones frente a la plantilla P6 auditada:
  1. Días: se calculan por resta de fechas reales (fin − inicio + 1). Un periodo invertido, una
     fecha que no es fecha o un periodo con cero días producen error; nunca un cero silencioso.
  2. Meses: el mes se toma de una fecha real, no de una etiqueta de texto. La búsqueda de índice
     y porcentaje es exacta por (año, mes). parsear_mes exige el formato AAAA-MM con dos cifras.
  3. Periodos sin porcentaje verificado (en particular, anteriores a enero de 1967): el cálculo
     se bloquea con un error que identifica el periodo, en lugar de tomar 0 % y diluir el
     promedio ponderado. La regla para esos periodos sigue PENDIENTE de definición normativa.

Convención de indexación (hallazgo 4, PENDIENTE): se conserva la de P6, mes final de cada
periodo para el porcentaje y para el IPC. Un periodo cuyo porcentaje cambia entre el mes
inicial y el final se rechaza para que el usuario lo divida.
"""
import re
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

DIAS_POR_SEMANA = Decimal(7)        # Ley 797 de 2003, art. 9, parágrafo 2
DIAS_POR_MES = Decimal(30)          # convención de P6 para el salario base semanal: /30 × 7
MES_MINIMO_SERIE = (1967, 1)        # inicio de la serie de porcentajes de P6 (hallazgo 3)
VIGENCIA_SISTEMA = (1994, 4)        # Ley 100 de 1993, art. 151

_RE_MES = re.compile(r"^(\d{4})-(0[1-9]|1[0-2])$")


def _m(x, q="0.01"):
    return Decimal(x).quantize(Decimal(q), rounding=ROUND_HALF_UP)


def parsear_mes(texto):
    """Convierte 'AAAA-MM' en (año, mes). Rechaza meses sin cero a la izquierda ('2012-6')."""
    m = _RE_MES.match(str(texto).strip())
    if not m:
        raise ValueError(f"Mes inválido {texto!r}: use el formato AAAA-MM con dos cifras (p. ej. 2012-06)")
    return int(m.group(1)), int(m.group(2))


def _tasa_verificada(anio, mes):
    if (anio, mes) < VIGENCIA_SISTEMA:
        return None
    if anio == 1994:
        return Decimal("11.5")   # 8 % + 3,5 %
    if anio == 1995:
        return Decimal("12.5")   # 9 % + 3,5 %
    if anio <= 2003:
        return Decimal("13.5")   # 10 % + 3,5 %; Ley 797 art. 7: "continuará en el 13.5%"
    if anio == 2004:
        return Decimal("14.5")
    if anio == 2005:
        return Decimal("15")
    if anio in (2006, 2007):
        return Decimal("15.5")
    return Decimal("16")         # Decreto 4982 de 2007


def porcentajes_verificados(hasta=(2026, 12)):
    """Tabla {(año, mes): porcentaje} desde abril de 1994 hasta `hasta`, con fuente verificada.

    Antes de abril de 1994 la tabla queda vacía: los porcentajes del régimen del ISS
    (Decreto 3041 de 1966 y siguientes) están PENDIENTES DE VERIFICACIÓN.
    """
    tabla = {}
    anio, mes = VIGENCIA_SISTEMA
    while (anio, mes) <= hasta:
        tabla[(anio, mes)] = _tasa_verificada(anio, mes)
        anio, mes = (anio + 1, 1) if mes == 12 else (anio, mes + 1)
    return tabla


def _es_fecha(x):
    return isinstance(x, date)


def indemnizacion_sustitutiva_por_periodos(periodos, fecha_reclamacion, ipc, porcentajes,
                                           edad_cumplida, declara_imposibilidad):
    """Liquida la indemnización sustitutiva a partir de la historia laboral por periodos.

    periodos: lista de (fecha_inicio, fecha_fin, salario_mensual) con fechas datetime.date.
    fecha_reclamacion: datetime.date; su mes da el IPC final.
    ipc: {(año, mes): índice}. porcentajes: {(año, mes): % de cotización}.
    Devuelve el detalle por periodo, el salario base semanal, el porcentaje ponderado,
    el valor y el estado de las condiciones del art. 37 (edad y declaración).
    """
    if not periodos:
        raise ValueError("Se requiere al menos un periodo de cotización")
    if not _es_fecha(fecha_reclamacion):
        raise ValueError("La fecha de reclamación debe ser una fecha, no un texto")
    clave_rec = (fecha_reclamacion.year, fecha_reclamacion.month)
    if clave_rec not in ipc:
        raise ValueError(f"No hay IPC para el mes de reclamación {clave_rec[0]}-{clave_rec[1]:02d}")
    ipc_rec = Decimal(str(ipc[clave_rec]))

    filas = []
    total_sem = Decimal(0)
    suma_sal = Decimal(0)
    suma_pct = Decimal(0)
    for n, (ini, fin, salario) in enumerate(periodos, start=1):
        if not (_es_fecha(ini) and _es_fecha(fin)):
            raise ValueError(f"Periodo {n}: inicio y fin deben ser fechas, no textos")
        dias = (fin - ini).days + 1
        if dias <= 0:
            raise ValueError(f"Periodo {n}: la fecha final {fin} es anterior a la inicial {ini}")
        if fin > fecha_reclamacion:
            raise ValueError(f"Periodo {n}: termina después de la fecha de reclamación")
        sal = Decimal(str(salario))
        if sal <= 0:
            raise ValueError(f"Periodo {n}: el salario debe ser mayor que cero")
        clave_ini, clave_fin = (ini.year, ini.month), (fin.year, fin.month)
        if clave_ini < MES_MINIMO_SERIE:
            raise ValueError(
                f"Periodo {n}: inicia antes de enero de 1967; no hay porcentaje de cotización "
                "verificado. Cálculo bloqueado (regla PENDIENTE de definición normativa)")
        pct_fin, pct_ini = porcentajes.get(clave_fin), porcentajes.get(clave_ini)
        if pct_fin is None or pct_ini is None:
            raise ValueError(
                f"Periodo {n}: sin porcentaje de cotización verificado para {clave_ini[0]}-{clave_ini[1]:02d}"
                f" o {clave_fin[0]}-{clave_fin[1]:02d}. Cálculo bloqueado")
        if Decimal(str(pct_ini)) != Decimal(str(pct_fin)):
            raise ValueError(f"Periodo {n}: el porcentaje cambia dentro del periodo; divídalo en el cambio de tasa")
        if clave_fin not in ipc:
            raise ValueError(f"Periodo {n}: no hay IPC para {clave_fin[0]}-{clave_fin[1]:02d}")
        pct = Decimal(str(pct_fin))
        semanas = Decimal(dias) / DIAS_POR_SEMANA
        indexado = sal * ipc_rec / Decimal(str(ipc[clave_fin]))
        total_sem += semanas
        suma_sal += semanas * indexado
        suma_pct += semanas * pct
        filas.append({"dias": dias, "semanas": semanas, "porcentaje": pct, "salario_indexado": indexado})

    sbc_semanal = suma_sal / total_sem / DIAS_POR_MES * DIAS_POR_SEMANA
    ppc = suma_pct / total_sem
    valor = sbc_semanal * total_sem * ppc / Decimal(100)
    return {
        "filas": filas,
        "dias_total": sum(f["dias"] for f in filas),
        "semanas_total": _m(total_sem, "0.0001"),
        "salario_base_semanal": _m(sbc_semanal),
        "porcentaje_ponderado_pct": _m(ppc, "0.0001"),
        "valor_indemnizacion": _m(valor),
        "edad_cumplida": bool(edad_cumplida),
        "declara_imposibilidad": bool(declara_imposibilidad),
        "condiciones_cumplidas": bool(edad_cumplida) and bool(declara_imposibilidad),
    }
