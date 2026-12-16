# Auditoría de la plantilla P6 (indemnización sustitutiva de pensión)

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.
Fecha de verificación: 2 de diciembre de 2026.
Insumo: archivo P6 de Drive/sesión, versión más reciente (modificación 3 de septiembre de 2026). Se leyeron sus fórmulas. No se copia contenido de la plantilla de terceros en este repositorio; se describen celdas y fórmulas.

## 1. Estructura de cálculo leída

1. Días de cotización (H8:H452): DAYS(fin, inicio) + 1, es decir, días calendario inclusivos.
2. Semanas (I): días / 7. Ley 797 de 2003, art. 9, parágrafo 2 (texto del Senado, ítem 22 de casos/fuentes_verificadas.md): la semana equivale a 7 días calendario. Fundamento verificado.
3. Porcentaje de cotización (J): búsqueda en IPC!A122:A820 y H122:H820, con etiqueta AAAA-MM del mes final del periodo. La serie tiene valores en puntos porcentuales (16 = 16 %).
4. Índice del mes final de cada periodo (N) y del mes de la reclamación (M): series IPC!C/D. Salario indexado (O) = salario × M / N.
5. Salario base semanal (P455) = (Σ semanas × salario indexado / Σ semanas) / 30 × 7.
6. Porcentaje promedio ponderado (H456) = Σ(semanas × %) / Σ semanas. Ponderación por semanas: confirmada por la plantilla (resuelve el supuesto pendiente de la función indemnizacion_sustitutiva en scripts/calculos_pensionales.py).
7. Total (P458) = SBC × semanas totales × PPC / 100.

## 2. Verificación numérica

Caso de prueba con tres periodos (1.000.000, 2.000.000 y 2.500.000 mensuales; fecha de reclamación junio de 2024), recalculado en LibreOffice con el día calculado mediante resta de fechas. Resultado de la plantilla: 29.060.337,42. Recalculo independiente en Python con los mismos índices: 29.060.337,42. Coinciden.

El módulo scripts/calculos_pensionales.py, con el SBC redondeado a centavos, da 29.060.337,56. La diferencia de 0,14 proviene del redondeo del SBC, no de la fórmula.

## 3. Hallazgos y riesgos

1. Función DAYS con fechas en texto. La fórmula de días concatena año, mes y día como texto y usa DAYS dentro de IFERROR(…, 0). En la prueba con LibreOffice, DAYS no evaluó y el error se convirtió en 0 días sin aviso. En Excel puede funcionar según la configuración regional. Riesgo alto de cero silencioso. Recomendación: reemplazar por DATE() o validar que cada periodo tenga días mayores que cero.
2. Meses sin cero a la izquierda. Si el usuario escribe 6 en lugar de 06, la etiqueta queda "2012-6" y la búsqueda ordenada puede devolver un índice o porcentaje de otro mes. La plantilla lo pide con dos cifras, pero no lo valida. Recomendación: validación de datos en columnas B, E, C y F.
3. Porcentajes antes de 1967. La serie de cotización (IPC!H) empieza en 1967-01. Los periodos anteriores quedan sin porcentaje, y la búsqueda devuelve un valor vacío o cero, mientras los días sí cuentan en el denominador. Efecto: el porcentaje promedio queda diluido. Riesgo alto para afiliados con cotizaciones anteriores a 1967. Pendiente de definición normativa.
4. Convención de indexación. El salario se indexa desde el mes final de cada periodo (columna N). El módulo de IBL del proyecto (art. 21 de la Ley 100) usa el mes inicial del periodo. El artículo 37 no fija el mes de indexación. Decisión pendiente para unificar criterios antes de construir la versión institucional.
5. Notas de la hoja CALCULO-IPC (texto de la plantilla). Citan la sentencia laboral 138 de 2024, la sentencia T-190 de 2015, las sentencias SL-16178 y SL-24369, los decretos 3041 de 1966, 2879 de 1985, 1476 de 1992, 1935 de 1973, 1730 de 2001 y 1833 de 2016 (art. 2.3.16.3.10), y el decreto 1474 de 1997 (art. 13). Ninguna de estas referencias está verificada en este proyecto. No se citan. Quedan PENDIENTES DE VERIFICACIÓN.
6. Porcentajes de cotización manuales. La nota V8 permite sobrescribir el porcentaje para el régimen subsidiado. Sin base normativa verificada. Se excluye de la versión institucional hasta verificarlo.
7. Condiciones del artículo 37 no modeladas. La plantilla no pide la edad cumplida ni la declaración de imposibilidad de seguir cotizando. La función de Python sí las recibe como indicadores. Riesgo: la plantilla puede liquidar una indemnización sin que se cumplan las condiciones legales. Debe agregarse un control de entrada en la versión institucional.
8. Titularidad. La hoja de instrucciones de la plantilla de terceros contiene un aviso de propiedad y de prohibición de reproducción. La versión institucional debe usar únicamente el nombre ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S. y no reproducir ese aviso.
9. Inexequibilidad del incremento de semanas para mujeres (Ley 797 de 2003, art. 9). La plantilla no aplica incremento de semanas por sexo, por lo que este punto no cambia su cálculo. Queda como PENDIENTE para la versión que sí lo aplique.

## 4. Pendientes para cerrar la versión institucional

1. Decidir el mes de indexación (final o inicial de cada periodo) y aplicarlo de forma uniforme en todas las plantillas.
2. Tratar los periodos anteriores a 1967 con una regla explícita, con fuente verificada.
3. Sustituir DAYS con texto por DATE() y agregar validaciones de entrada.
4. Agregar controles de edad y de declaración de imposibilidad.
5. Verificar en fuente oficial las referencias de la hoja de notas antes de citarlas.

## 5. Estado de corrección (11 de diciembre de 2026)

Los hallazgos 1, 2 y 3 quedan corregidos en la versión institucional nueva ALIADO_PEN07_IndemnizacionSustitutiva v1.0 (biblioteca/plantillas), construida con scripts/construir_pen07_institucional.py y con referencia en scripts/indemnizacion_sustitutiva.py. La función indemnizacion_sustitutiva de scripts/calculos_pensionales.py se conserva sin cambios. Las pruebas de tests/test_pen07_indemnizacion_sustitutiva.py reproducen cada riesgo y su corrección.

1. Hallazgo 1: días por resta de fechas reales; ERROR visible y resultado bloqueado ante texto, periodo invertido o cero días.
2. Hallazgo 2: entrada por fechas con validación de datos y búsqueda exacta por mes; sin etiquetas AAAA-MM de texto.
3. Hallazgo 3: periodos anteriores a 1967, o sin porcentaje verificado, bloquean el cálculo en lugar de diluir el promedio. La regla de fondo para esos periodos sigue PENDIENTE de definición normativa.
4. Hallazgo 7: la plantilla nueva pide la edad cumplida y la declaración de imposibilidad (controles C11 y C12).
Siguen abiertos los hallazgos 4, 5, 6 y 9 y los pendientes de la sección 4, numerales 1, 2 y 5.

## 6. Versión 1.1 (16 de diciembre de 2026)

ALIADO_PEN07_IndemnizacionSustitutiva v1.1 incorpora el texto literal del art. 37 de la Ley 100 de 1993 y del art. 9 de la Ley 797 de 2003, releídos en el Gestor Normativo de Función Pública el 16 de diciembre de 2026. No cambia fórmulas ni resultados.

Hallazgo 9: se mantiene abierto con una precisión. El texto del Gestor Normativo del art. 9 no anota inexequibilidad sobre el incremento de semanas para mujeres; la nota del ítem 22 de casos/fuentes_verificadas.md, basada en la Secretaría del Senado, sí la registra. La discrepancia queda PENDIENTE DE VERIFICACIÓN hasta leer la providencia. La plantilla no aplica semanas distintas por sexo.
