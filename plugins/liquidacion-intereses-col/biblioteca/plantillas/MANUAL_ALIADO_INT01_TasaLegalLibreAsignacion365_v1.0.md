# Manual de uso — ALIADO_INT01_TasaLegalLibreAsignacion365 (versión 1.0)

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.
Fecha de corte: 2 de diciembre de 2026. Estado: PENDIENTE_ACTUALIZACION.

## 1. Finalidad y alcance
Liquida intereses corrientes y de mora sobre un capital en un periodo, con la tasa del Histórico TIBC de la Superfinanciera de cada mes. Método: interés simple = capital × TEA × días / 365.

## 2. Requisitos previos
1. Capital en pesos, fecha de inicio del periodo y fecha hasta donde se liquida.
2. Verificar que las tasas de 4 BASE DE DATOS correspondan a la TIBC certificada por la Superfinanciera para cada mes.

## 3. Pasos
1. En "2 DATOS DE ENTRADA" escriba expediente, cliente, capital, fecha de inicio y fecha hasta (celdas amarillas).
2. Revise "9 CONTROL DE CALIDAD": todas las filas deben decir OK.
3. Lea "6 RESULTADOS" y "7 INFORME".
4. Para el PDF, ejecute la macro GenerarInforme (archivo ALIADO_Informe.bas, carpeta 05 de Drive).

## 4. Metodología
Por cada mes del periodo: días = días del mes dentro del periodo; interés corriente = capital × TIBC % / 100 × días / 365; mora de referencia = capital × (1,5 × TIBC %) / 100 × días / 365.

## 5. Interpretación
El interés corriente es el que corresponde a la TIBC del mes. La mora de referencia usa 1,5 veces la TIBC; esa regla y su factor están PENDIENTES de texto oficial.

## 6. Ejemplo con datos ficticios
Capital 10.000.000; del 01/01/2026 al 30/09/2026 (273 días). Interés corriente 1.366.369,86; mora de referencia 2.049.554,79.

## 7. Actualización
Las tasas nuevas se agregan en "4 BASE DE DATOS" con el primer día del mes. Registre el cambio en "10 HISTORIAL". No modifique fórmulas: las hojas de cálculo están protegidas sin contraseña.

## 8. Compatibilidad
Microsoft Excel 2016 o superior, y LibreOffice. El libro no tiene macros; la macro de informe está en ALIADO_Informe.bas.

## 9. Errores frecuentes
- "ERROR" en C3: falta la TIBC de un mes del periodo en 4 BASE DE DATOS.
- "ERROR" en C4: la fecha de inicio o la de fin no coincide con el cálculo de días; revise las fechas.
- "ERROR" en C5: la fecha hasta supera el último mes de la base de tasas.

## 10. Limitaciones y advertencias
1. PENDIENTE: factor de mora 1,5 (art. 884 Código de Comercio, texto no leído).
2. PENDIENTE: contraste directo de las TIBC con el histórico oficial de la Superfinanciera en esta versión.
3. La convención de 365 días es un método adoptado, no una norma.
4. Herramienta de apoyo: no sustituye la verificación del abogado responsable.

## 11. Respaldo y recuperación
Guarde una copia con la fecha del cálculo. Para recuperar, use la copia de "07 RESPALDOS HISTORICOS" en Drive.
