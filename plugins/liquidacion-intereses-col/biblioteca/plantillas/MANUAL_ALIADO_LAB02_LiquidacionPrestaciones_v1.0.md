# Manual de uso — ALIADO_LAB02_LiquidacionPrestaciones (versión 1.0)

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S. Fecha de corte: 2 de diciembre de 2026. Estado: PENDIENTE_VERIFICACION.

## Finalidad
Calcula cesantías, intereses sobre cesantías, prima y vacaciones de un periodo de contrato.

## Fundamento
- CST art. 249 (cesantía de un mes por año, proporcional), art. 306 (prima de 30 días por año, proporcional) y art. 186 (15 días hábiles de vacaciones por año): verificados en texto (leyes.co, diciembre de 2026).
- PENDIENTE: intereses del 12 % sobre cesantías (Ley 52 de 1975, texto no leído); base del auxilio de transporte en cesantías y prima (Ley 1 de 1963, no leída).

## Pasos
1. En "2 DATOS DE ENTRADA" escriba expediente, cliente, salario mensual, auxilio de transporte mensual, fecha de inicio y fecha de terminación.
2. Revise "9 CONTROL DE CALIDAD": todas las filas deben decir OK.
3. Lea "6 RESULTADOS" y "7 INFORME".

## Metodología
Días = convención 30/360 inclusiva (igual que la función de cálculo del proyecto). Cesantías = prima = (salario + auxilio) × días / 360. Intereses = cesantías × días × 12 % / 360. Vacaciones = salario × días / 720 (solo salario).

## Ejemplos ficticios (verificados en el libro)
- Salario 1.000.000, sin auxilio, 01/01/2026 a 31/12/2026: 360 días; cesantías 1.000.000; intereses 120.000; prima 1.000.000; vacaciones 500.000; total 2.620.000.
- Salario 1.000.000, auxilio 100.000, mismo periodo: cesantías 1.100.000; intereses 132.000; prima 1.100.000; vacaciones 500.000; total 2.832.000.
- Salario 1.500.000, auxilio 200.000, 15/03/2026 a 30/09/2026: 196 días; total 2.319.915.

## Advertencias y pendientes
1. PENDIENTE: 12 % de intereses (Ley 52 de 1975).
2. PENDIENTE: base del auxilio de transporte en cesantías y prima (Ley 1 de 1963).
3. PENDIENTE: convención de 360 días según jurisprudencia.
4. No sustituye la verificación del abogado responsable.

## Respaldo
Guarde una copia con la fecha del cálculo. Recuperación desde "07 RESPALDOS HISTORICOS" en Drive.
