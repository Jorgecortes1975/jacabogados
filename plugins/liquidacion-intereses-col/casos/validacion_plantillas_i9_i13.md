# Validación previa de plantillas i9 a i13 (2 de diciembre de 2026)

Validación antes de cambiar nada. Archivos revisados sin ejecutar macros.

## Hallazgos comunes
1. Todas usan TNA = ((EA/100+1)^0,08333 − 1) × 12 × 100 o TNA/12 con base 30. El exponente 0,08333 es una aproximación de 1/12; la diferencia en TNA es de unas milésimas de punto porcentual, pero la base 30 y la conversión TNA/12 chocan con la decisión adoptada (interés simple = TEA × días / divisor).
2. Las macros de cálculo (calculoIntereses) usan capital × tasa / 100 / 30 × días.

## Por plantilla
1. i9 (tasa pactada). Entrada J7 convierte la tasa pactada a TNA/12. Tabla: H = G × 12 (nominal) y mora I = H × 1,5. Aplica el tope de 1,5 sobre la tasa nominal y no sobre la efectiva. Error de concepto. Corregir antes de usar.
2. i10 (DTF en condenas administrativas, Ley 1437). Macros distintas (Liquide, LiqPer, MenorDe) pero el cálculo de interés es el mismo de la familia. La fuente de la DTF no está en la plantilla y no la pude verificar. Pendiente: confirmar la norma (arts. 192 y 195 CPACA) y la serie DTF oficial.
3. i11 (corrección monetaria, crédito de vivienda). Hoja de 19.814 filas con UVR. No incluye la serie de UVR; no puedo validar sus valores sin la fuente del Banco de la República. Mora con el mismo cálculo de familia.
4. i12 (proyector de créditos). Conversión E17 = TNA/12 para la cuota. Interés mensual = saldo × tasa mensual. Validación numérica pendiente (requiere comparar la cuota con la fórmula de amortización francesa).
5. i13 (microcréditos). Mismo cálculo de familia. Usa una serie de tasas que debe ser la de la modalidad de microcrédito certificada por la Superfinanciera; la fuente no está en la plantilla. Pendiente.

## Resultado de la validación
- Ninguna de las cinco puede declararse válida todavía.
- i9 y la tabla de mora de i5A/i9 tienen un error de concepto (tope sobre TNA).
- Las cinco dependen de la decisión de método de conversión, todavía sin tomar.
- i10, i11 e i13 dependen de series (DTF, UVR, microcrédito) que no están en los archivos.

## Reconstrucción de i1 (2 de diciembre de 2026)
Fuente oficial: Histórico TIBC de la Superfinanciera, modalidad consumo y ordinario (página de categoría 10829; archivo histórico idFile=1069305).

Validación de la plantilla original frente a la fuente oficial: 33 de 33 meses coinciden de enero de 2024 a septiembre de 2026. Octubre, noviembre y diciembre de 2026 no están en la plantilla original; la fuente oficial los publica: octubre 19,06 (Res. 1472), noviembre 18,89 (Res. 1707), diciembre 19,51 (Res. 1908).

Libro reconstruido: plantilla/Liquidacion_i1_intereses_365_dias.xlsx. Sin macros, 1.284 fórmulas, cero errores tras recálculo.
Pruebas contra cálculo independiente:
- Enero a septiembre de 2026, capital 10.000.000: adoptado 1.366.369,86 (referencia 1.366.369,87, redondeo por tramo); plantilla con exponente 1/12 exacto 1.280.927,36; plantilla original con 0,08333: 1.280.875,76. La aproximación 0,08333 cambia el resultado en unos 52 pesos.
- Periodo parcial 15/11/2025 a 10/02/2026: 398.706,85, coincide.
- Corriente y mora (1/01/2026 a 30/06/2026 con mora hasta 30/09/2026): corriente 875.284,93 (referencia 875.284,94) y mora 2.049.554,79, coincide.

Pendiente: cargar el histórico completo desde 1971 y verificar los años anteriores a 2024; las demás modalidades (microcrédito, bajo monto) no están incluidas.
