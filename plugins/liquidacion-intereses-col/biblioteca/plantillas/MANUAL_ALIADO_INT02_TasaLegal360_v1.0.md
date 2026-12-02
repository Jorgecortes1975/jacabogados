# Manual de uso — ALIADO_INT02_TasaLegal360 (versión 1.0)

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S. Fecha de corte: 2 de diciembre de 2026. Estado: PENDIENTE_VERIFICACION.

## Finalidad
Liquida intereses corrientes y de mora con la TIBC mensual de la Superfinanciera, en año de 360 días.

## Pasos
1. Diligencie en "2 DATOS DE ENTRADA" expediente, cliente, capital, fecha de inicio y fecha hasta.
2. Revise "9 CONTROL DE CALIDAD": todas las filas deben decir OK.
3. Lea "6 RESULTADOS" y "7 INFORME". Para el PDF, ejecute GenerarInforme (ALIADO_Informe.bas).

## Métodos
Principal: interés corriente = capital × TIBC % / 100 × días / 360. Mora de referencia = capital × 1,5 × TIBC % / 100 × días / 360.
Referencia de la plantilla original: mensual = (1+TEA)^(1/12) − 1, sobre 30 días. Se muestra solo para comparar.

## Ejemplo ficticio
Capital 10.000.000; del 01/01/2026 al 30/09/2026 (273 días). Interés corriente 1.385.347,22; mora de referencia 2.078.020,83; referencia de la plantilla original 1.280.927,36.

## Advertencias y pendientes
1. PENDIENTE: fundamento normativo del año de 360 días. Hasta verificarlo, use este libro solo como comparación.
2. PENDIENTE: factor de mora 1,5 (art. 884 Código de Comercio, texto no leído).
3. PENDIENTE: contraste directo de las TIBC con el histórico oficial.
4. Herramienta de apoyo: no sustituye la verificación del abogado responsable.

## Respaldo
Guarde una copia con la fecha del cálculo. Recuperación desde "07 RESPALDOS HISTORICOS" en Drive.
