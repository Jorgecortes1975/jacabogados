---
name: lucro-cesante
description: Cálculo de lucro cesante consolidado (pasado) y futuro por matemática financiera (valor presente de rentas mensuales con descuento y crecimiento). Usar cuando se pida liquidar pérdida de ingresos pasada o futura en una demanda de responsabilidad o indemnización.
---

# Lucro cesante: pasado y futuro

## Qué hace

Usa `scripts/calculos_laborales_civiles.py`:

1. `lucro_cesante_pasado(ingreso_mensual, meses_transcurridos, factor_actualizacion=1.0)`. Consolidado sin intereses.
2. `lucro_cesante_futuro(ingreso_mensual, meses_perdidos, tasa_descuento_mensual, crecimiento_mensual=0.0)`. Valor presente de una renta mensual vencida, con fórmula R × [1 − ((1+g)/(1+i))^n] / (i − g), o R × n/(1+i) si i = g.

## Estado de verificación (al 2 de diciembre de 2026)

1. La fórmula de valor presente es matemática financiera. Se prueba contra la suma directa de flujos en las pruebas del módulo.
2. El método que aplica la jurisdicción para el lucro cesante (tasa técnica o de descuento, interés puro, actualización por índice, tabla de mortalidad o de supervivencia) no fue verificado en jurisprudencia oficial. Por eso el resultado sale marcado PENDIENTE.
3. Los intereses sobre el consolidado no están implementados. Requieren definir el método.

## Parámetros que deben fijarse y justificarse

1. Ingreso mensual base: ingreso probado, con soporte. No presumirlo.
2. Meses pasados: desde el hecho dañoso hasta la fecha de corte.
3. Meses futuros: desde el corte hasta el fin del periodo de pérdida. Debe soportarse en la vida probable, la edad de jubilación o la duración del vínculo. No usar un número sin fundamento.
4. Tasa de descuento mensual: debe provenir del método del despacho o del tribunal. No usar la tasa de hoy sin justificar.
5. Crecimiento mensual: solo si hay prueba de incremento del ingreso.
6. Índice de actualización: si se decide actualizar el consolidado, la razón de índices oficiales debe documentarse.

## Procedimiento

1. Fijar los parámetros anteriores con soporte documental.
2. Calcular consolidado y futuro por separado.
3. Verificar que los meses futuros no se superponen con el consolidado.
4. Revisar el método con la jurisprudencia aplicable antes de presentar.

## Salida obligatoria

Consolidado y futuro por separado, con cada parámetro, su fuente y el estado de verificación. Ninguna cifra es definitiva sin la validación del método.
