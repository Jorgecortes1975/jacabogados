# Manual de uso — ALIADO_INT03_TasaDiariaLegal (versión 1.0)

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S. Fecha de corte: 2 de diciembre de 2026. Estado: PENDIENTE_VERIFICACION.

## Finalidad
Liquida intereses corrientes y de mora con la tasa diaria equivalente a la TIBC mensual de la Superfinanciera.

## Pasos
1. Diligencie en "2 DATOS DE ENTRADA" expediente, cliente, capital, fecha de inicio y fecha hasta.
2. Revise "9 CONTROL DE CALIDAD": todas las filas deben decir OK.
3. Lea "6 RESULTADOS" y "7 INFORME". Para el PDF, ejecute GenerarInforme (ALIADO_Informe.bas).

## Método
Interés corriente = capital × [(1 + TIBC %/100)^(1/365) − 1] × días. Mora de referencia = capital × [(1 + 1,5 × TIBC %/100)^(1/365) − 1] × días.

## Ejemplo ficticio
Capital 10.000.000; del 01/01/2026 al 30/09/2026 (273 días). Interés corriente 1.254.826,60; mora de referencia 1.811.191,62.

## Advertencias y pendientes
1. PENDIENTE: base normativa de la tasa diaria equivalente. No la use en un expediente hasta verificarla.
2. PENDIENTE: factor de mora 1,5 (art. 884 Código de Comercio, texto no leído).
3. PENDIENTE: contraste directo de las TIBC con el histórico oficial.
4. Herramienta de apoyo: no sustituye la verificación del abogado responsable.

## Respaldo
Guarde una copia con la fecha del cálculo. Recuperación desde "07 RESPALDOS HISTORICOS" en Drive.
