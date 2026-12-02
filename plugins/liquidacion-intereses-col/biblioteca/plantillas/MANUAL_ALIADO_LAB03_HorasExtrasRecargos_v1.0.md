# Manual de uso — ALIADO_LAB03_HorasExtrasRecargos (versión 1.0)

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S. Fecha de corte: 2 de diciembre de 2026. Estado: PENDIENTE_VERIFICACION.

## Finalidad
Calcula el valor de horas extras y recargos, con la jornada y el recargo dominical y festivo vigentes en la fecha de liquidación.

## Fundamento verificado en texto
- CST art. 168: recargo nocturno 35 %, extra diurna 25 %, extra nocturna 75 %.
- Ley 2101 de 2021, arts. 2 y 3: jornada máxima (47, 46, 44 y 42 horas según la fecha).
- Ley 2466 de 2025, art. 14, parágrafo transitorio: recargo dominical y festivo 75 %, 80 %, 90 % o 100 % según la fecha, o 100 % si el empleador lo aplica.

## Pasos
1. En "2 DATOS DE ENTRADA" escriba expediente, cliente, salario mensual, fecha de liquidación y si el empleador aplica el 100 %.
2. Escriba las horas de cada concepto en la tabla amarilla (el ejemplo viene con 2 horas extra diurnas y 1 hora extra festiva diurna).
3. Revise "9 CONTROL DE CALIDAD": todas las filas deben decir OK.
4. Lea "6 RESULTADOS" y "7 INFORME".

## Metodología
Horas mensuales = jornada semanal × 30 / 7 (con 42 horas: 180). Valor hora = salario / horas mensuales. Valor de cada concepto = valor hora × factor × horas. Factores: extra diurna 1,25; extra nocturna 1,75; recargo nocturno 0,35; extra dominical o festiva diurna 1 + R + 0,25; extra dominical o festiva nocturna 1 + R + 0,75; recargo dominical o festivo diurno R; recargo dominical o festivo nocturno R + 0,35. R = recargo dominical y festivo aplicable.

## Ejemplo ficticio
Salario 2.000.000; fecha 02/12/2026 (jornada 42, R = 90 %); 2 horas extra diurnas y 1 hora extra festiva diurna. Valor hora 11.111,11; extra diurna 27.777,78; extra festiva diurna 23.888,89; total 51.666,67.

## Advertencias y pendientes
1. PENDIENTE: si el recargo dominical se acumula con la hora extra (jurisprudencia de la Sala Laboral). La plantilla lo suma; no lo use en un expediente sin verificar.
2. PENDIENTE: la convención jornada × 30 / 7 es de cálculo, no mandato legal.
3. Herramienta de apoyo: no sustituye la verificación del abogado responsable.

## Respaldo
Guarde una copia con la fecha del cálculo. Recuperación desde "07 RESPALDOS HISTORICOS" en Drive.
