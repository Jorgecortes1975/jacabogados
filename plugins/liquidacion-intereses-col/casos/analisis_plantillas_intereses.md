# Análisis de las plantillas de intereses (i1, i2, i3, i4, i4A)

Fecha de análisis: 2 de diciembre de 2026. Archivos revisados sin ejecutar macros.

## Estructura común
Hoja "Entrada de Datos" visible; "Tabla Intereses" oculta con 806 meses (1960-01 a 2026-12); hoja "Liquidación" oculta. Macro `Liquidar` con funciones `Buscar` (VLookup sobre Tabla Intereses!D4:F917) y `calculoIntereses`.

## Hallazgos por plantilla

1. i1 (365 días). La tasa de la tabla (columna E) es TNA = ((EA/100+1)^0,08333 − 1) × 12 × 100. La macro divide esa TNA entre 12 y luego calcula capital × (tasa/100) / 30 × días. Base mixta: el título dice años de 365 días, pero el cálculo usa 30 días por mes. El exponente 0,08333 es una aproximación de 1/12. Mora: tasa efectiva anual × 1,5, convertida a TNA del mismo modo.
2. i2 (360 días). Misma fórmula de cálculo que i1; el título dice años de 360 días. Revisar la base real (no pude confirmar la línea de cálculo de i2 en esta pasada).
3. i3 (tasa diaria). La tabla calcula la tasa diaria efectiva (1+EA)^(1/365) − 1 y la macro aplica capital × tasa × días. Es la conversión exponencial correcta por día, pero linealizada dentro del año, lo que da menos que la EA certificada en un año completo.
4. i4 (DIAN, última tasa). Usa EA de la fila anterior (cadena de fórmulas) y la tasa mora = EA × 1,5 − 2 puntos, dividida entre 365 o 366 según la columna. La propia cabecera de la macro dice que el método es "ilógico"; es una regla de la DIAN no verificada en fuente oficial.
5. i4A (DIAN, diferentes tasas). Igual que i4 pero con tasas mensuales distintas por periodo.

## Tasas de referencia (IBC, efectivo anual)
Valores de la tabla que coinciden con las publicaciones de la Superfinanciera consultadas: dic. 2025 = 16,68; abr. 2026 = 17,84; sep. 2026 = 19,49.
Faltan oct. 2026 (19,06 según publicación de la SFC) y nov. 2026 (18,89 según búsqueda; no abierta la publicación). Las plantillas terminan en septiembre de 2026 (nota B16 de la hoja de entrada).
Valores de junio y julio de 2026 idénticos (19,19): verificar en la publicación.

## Validación numérica (caso de prueba, capital 10.000.000, enero a septiembre de 2026, 273 días)
- Plantilla i1 (TNA/12, base 30): 1.280.875,76
- Decisión adoptada (TEA × días / 365): 1.366.369,87
- Diferencia: −85.494,11 (−6,26 %) a favor de la plantilla original en sentido contrario, es decir, la plantilla da menos interés.

## Conclusión
Las plantillas de intereses no siguen la decisión de conversión adoptada. El método de la plantilla da menos interés que la TEA certificada. La decisión sobre cuál método usar corresponde al abogado y al juzgado; la plantilla debe permitir ambos, con la justificación escrita de cada uno.

## Pendiente
1. Confirmar el método que aplica cada juzgado para tasas mensuales o efectivas.
2. Cargar oct. y nov. de 2026 solo desde la publicación oficial.
3. Confirmar la regla de la DIAN (i4, i4A) con el texto oficial antes de usarla.
4. Reconstruir como .xlsx con fórmulas, sin macros, con la regla elegida y la alternativa.

## Segunda tanda: i5, i5A, i6, i7, i8 (analizadas 2 de diciembre de 2026)

1. i5 (mora con tasa mensual legal vigente, tracto sucesivo). Mismo cálculo que i1: tasa = TNA/12 (columna E de la tabla) y capital × tasa/100 / 30 × días. Mora = EA × 1,5 convertida a TNA con exponente 0,08333. Mismo defecto de base y de conversión que i1.
2. i5A (mora con tasa pactada, tracto sucesivo). La macro calcula igual que i5, pero las columnas de la tabla son incoherentes: la columna "Efect Anual" de mora es H × 1,5, es decir, 1,5 veces la TNA y no la TEA; la columna "Anual" usa G × 12. Error severo: la tasa de mora queda subestimada. Hay que corregirla antes de usar la plantilla.
3. i6 (intereses de mora en cuotas de administración de propiedad horizontal). Hoja PH con macros AjustarLiquidacion, Normalizar y Restablecer; IPC oculto. No es una tabla de tasas de intereses. Sin análisis de la fórmula de tasa en esta pasada: pendiente.
4. i7 (intereses civiles al 6 % anual, art. 2232 C.C., según el manual). La tasa de la tabla es 6 % EA, pero la columna mensual se calcula con TNA = ((6/100+1)^0,08333 − 1) × 12 × 100 = 5,84 %, y el cálculo es igual que i1 (TNA/12 sobre base 30). La plantilla liquida menos que el 6 % efectivo anual que ella misma cita. Corregirla según la decisión de conversión.
5. i8 (actualización anual de cuotas de alimentos e intereses de mora). Hojas PH, IMP, Entrada de Datos, Tabla Intereses, Liquidación, IPC e INCR. Incremento anual con IPC o SMLMV según tabla INCR (2003-1000 en U14 indica una tabla de incrementos). Macros AjusteLiquidacion y Normalizar. Pendiente: verificar la tabla INCR y la fórmula de incremento.

## Resumen de la tanda
Las cinco comparten la conversión TNA/12 con base 30 o la aproximación 0,08333. La decisión adoptada (interés simple con TEA × días / divisor) no coincide con ninguna de ellas. i5A tiene un error de columna (mora sobre TNA). i8 y i6 requieren revisión de sus tablas de incremento y de sus hojas auxiliares.
