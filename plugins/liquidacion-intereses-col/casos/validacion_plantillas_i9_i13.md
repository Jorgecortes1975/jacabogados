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
