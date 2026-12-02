---
name: cuota-alimentaria
description: Cálculo de cuota alimentaria como porcentaje de ingresos con piso opcional. Usar cuando se pida tasar alimentos, aunque el porcentaje y el criterio de tasación deben justificarse con la providencia y la norma vigente.
---

# Cuota alimentaria

## Qué hace

Usa `scripts/calculos_laborales_civiles.py`: `cuota_alimentaria(ingreso_mensual, porcentaje, minimo_legal=None)`. Calcula ingreso × porcentaje y, si hay piso, toma el mayor de los dos.

## Estado de verificación (al 2 de diciembre de 2026)

1. Arts. 411 y 413 C.C.: confirmado en fuentes secundarias que se deben alimentos al cónyuge, descendientes y ascendientes (art. 411), y que los alimentos se dividen en congruos y necesarios (art. 413). El texto oficial no fue leído.
2. Art. 419 C.C. (criterios de tasación): se menciona en fuentes secundarias. El contenido no fue confirmado.
3. Arts. 129 y 130 Ley 1098 de 2006 (Código de Infancia y Adolescencia): fuentes de conceptos del ICBF mencionan presunción de ingreso igual al salario mínimo cuando no hay prueba de solvencia. El porcentaje tope no fue confirmado en fuente oficial. No usar un porcentaje de sentencias concretas como regla general.

## Parámetros que deben fijarse y justificarse

1. Ingreso mensual del obligado: probado. Si no hay prueba, la presunción legal debe verificarse en el texto oficial antes de aplicarla.
2. Porcentaje: no se fija en el código. Lo define el juez o la negociación, con soporte en la necesidad del alimentario y la capacidad del obligado.
3. Piso: solo si el juez lo fija o si la norma lo exige, con la cita verificada.
4. Tipo de alimentos (congruos o necesarios): determina el alcance del concepto. Debe motivarse.

## Procedimiento

1. Reunir: ingresos probados del obligado, necesidades del alimentario, soportes de gastos y parentesco.
2. Calcular con el porcentaje y el piso fijados.
3. Documentar si la cuota es provisional o definitiva, y su periodicidad.
4. No aplicar ningún porcentaje sin justificación en la providencia o en el acuerdo.

## Salida obligatoria

Cálculo por porcentaje, piso aplicado, cuota resultante, parámetros y estado de verificación. Indicar que la cuota no es una tasación judicial sin la providencia que la fije.
