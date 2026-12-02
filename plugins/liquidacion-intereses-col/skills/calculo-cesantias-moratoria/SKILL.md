---
name: calculo-cesantias-moratoria
description: Cálculo de la indemnización moratoria por salarios y prestaciones (art. 65 CST) y de la sanción por no consignar cesantías en el fondo (art. 99 num. 3 Ley 50 de 1990). Usar cuando se pida liquidar sanción moratoria laboral o sanción por cesantías consignadas tarde.
---

# Indemnización moratoria y sanción por cesantías

## Qué hace

Calcula dos conceptos con días de retardo y salario diario, usando `scripts/calculos_laborales_civiles.py`:

1. `indemnizacion_moratoria_art65(salario_mensual, fecha_terminacion, fecha_pago, tope_dias=None)`.
2. `sancion_cesantias_ley50_num3(salario_mensual, fecha_pago, anio_causacion, fecha_limite=None)`.

## Estado de verificación (al 2 de diciembre de 2026)

1. Art. 65 CST: el artículo fue modificado por el art. 29 de la Ley 789 de 2002 y la regla base es de un día de salario por cada día de retardo. El texto vigente y el límite temporal (las fuentes mencionan 24 meses) no se confirmaron en fuente oficial. Por eso `tope_dias` vale None por defecto y el resultado queda marcado como PENDIENTE.
2. Art. 99 num. 3 Ley 50 de 1990: las fuentes secundarias coinciden en un día de salario por cada día de retardo desde el 15 de febrero del año siguiente. El texto oficial no fue leído. La prescripción no está analizada.

## Criterios de cálculo (todos a confirmar con la providencia)

1. Salario diario: salario mensual dividido entre 30, redondeado a centavos. Otro criterio cambia el resultado.
2. Días de retardo del art. 65: desde el día siguiente a la terminación hasta la fecha de pago, sin contar el primer día.
3. Días de la sanción de cesantías: desde el 15 de febrero del año siguiente hasta la fecha de pago.
4. Sin tope por defecto. Si la providencia o el texto vigente fijan un límite, pasarlo en `tope_dias`.

## Procedimiento

1. Reunir: salario mensual del último periodo, fecha de terminación, fecha de pago, año de causación de las cesantías.
2. Ejecutar el cálculo y revisar `estado_verificacion` de cada resultado.
3. Presentar los dos conceptos por separado. No sumarlos sin verificar que no se cobran dos veces.
4. Documentar en la respuesta los criterios y los parámetros usados.

## Salida obligatoria

Concepto, salario diario, días, valor, parámetros usados y estado de verificación. Si el estado es PENDIENTE, la cifra es provisional.

## Caso de referencia verificado contra sentencia

La Sentencia de Segunda Instancia del Tribunal Superior de Medellín (30/10/2026, radicado 050013105008202200355 01) fija: cesantías 642.117, intereses a cesantías 27.396, sanción por intereses 27.396, prima 642.117, vacaciones 321.058 y moratoria del artículo 65 de 43.342.892. Estas seis cifras las reproduce `scripts/caso_sentencia_medellin_2026.py` con el método deducido de la propia sentencia (salario diario = total devengado / días laborados; 720 días de moratoria; redondeo al peso más cercano; intereses truncados). Detalle en `casos/sentencia_tribunal_medellin_2026.md`.

Diferencia con la regla general de este módulo: `indemnizacion_moratoria_art65` usa por defecto el último salario dividido entre 30 y no aplica tope. Para reproducir la sentencia hay que usar el método del script del caso.
