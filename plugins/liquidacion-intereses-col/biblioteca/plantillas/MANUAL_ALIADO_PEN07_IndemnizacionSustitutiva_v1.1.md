# Manual de uso — ALIADO_PEN07_IndemnizacionSustitutiva (versión 1.1)

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.
Fecha de verificación normativa: 16 de diciembre de 2026 (texto legal) y 11 de diciembre de 2026 (porcentajes de cotización). Estado: PENDIENTE_ACTUALIZACION.

## 1. Finalidad y alcance
Liquida la indemnización sustitutiva de la pensión de vejez de la Ley 100 de 1993, artículo 37, a partir de la historia laboral por periodos. Es la versión institucional que reemplaza, para uso del despacho, la plantilla P6 auditada en casos/auditoria_P6_indemnizacion_sustitutiva.md. Corrige los hallazgos 1, 2 y 3 de esa auditoría. La plantilla P6 de terceros no se modifica ni se reproduce.

## 2. Texto legal verificado
Fuente: Gestor Normativo de Función Pública, consulta del 16 de diciembre de 2026 (norma.php?i=5248 y norma.php?i=7223).

1. Ley 100 de 1993, artículo 37: "Las personas que habiendo cumplido la edad para obtener la pensión de vejez no hayan cotizado el mínimo de semanas exigidas, y declaren su imposibilidad de continuar cotizando, tendrán derecho a recibir, en sustitución, una indemnización equivalente a un salario base de liquidación promedio semanal multiplicado por el número de semanas cotizadas; al resultado así obtenido se le aplica el promedio ponderado de los porcentajes sobre los cuales haya cotizado el afiliado." El Gestor no registra modificación del artículo.
2. Ley 797 de 2003, artículo 9, que modifica el artículo 33 de la Ley 100. Numeral 1: 55 años la mujer y 60 el hombre; desde el 1 de enero de 2014, 57 y 62. Numeral 2: 1.000 semanas en cualquier tiempo; desde el 1 de enero de 2005 se incrementan en 50 y desde el 1 de enero de 2006 en 25 cada año, hasta 1.300 semanas en 2015. Parágrafo 2: "se entiende por semana cotizada el periodo de siete (7) días calendario."
3. PENDIENTE DE VERIFICACIÓN: el incremento de semanas del numeral 2, inciso 2, en relación con las mujeres. El texto del Gestor Normativo no trae nota de inexequibilidad sobre ese inciso. La nota del proyecto basada en la Secretaría del Senado (casos/fuentes_verificadas.md, ítem 22) sí la registra, con efectos diferidos. No se identificó ni se leyó la providencia. La plantilla no aplica ningún número de semanas distinto por sexo y no usa la edad ni las semanas mínimas en sus fórmulas: solo pide que el usuario declare cumplida la edad (control C11).

## 3. Requisitos previos
1. Historia laboral: fecha inicial, fecha final y salario mensual de cada periodo.
2. Fecha de la reclamación.
3. Soporte de la edad cumplida y de la declaración de imposibilidad de seguir cotizando (condiciones del artículo 37).

## 4. Pasos
1. Diligencie las celdas amarillas de "2 DATOS DE ENTRADA". Inicio y fin deben ser fechas de Excel; la validación de datos rechaza texto.
2. Si un periodo cruza un cambio de porcentaje de cotización (por ejemplo, de diciembre de 2003 a enero de 2004), divídalo en dos filas.
3. Revise "9 CONTROL DE CALIDAD". Cualquier ERROR en C1 a C10 bloquea el resultado, que aparece como BLOQUEADO.
4. Lea "6 RESULTADOS" y "7 INFORME". Para otro asunto, copie el libro limpio de la biblioteca.

## 5. Metodología
1. Días = fecha final − fecha inicial + 1 (resta de fechas reales).
2. Semanas = días / 7. Ley 797 de 2003, art. 9, parágrafo 2: la semana cotizada es el periodo de siete días calendario.
3. Porcentaje de cotización: búsqueda exacta del mes final (y del mes inicial, que debe coincidir) en "4 BASE DE DATOS".
4. Salario indexado = salario × IPC del mes de reclamación / IPC del mes final del periodo.
5. Salario base semanal = (Σ semanas × salario indexado / Σ semanas) / 30 × 7.
6. Porcentaje ponderado = Σ (semanas × porcentaje) / Σ semanas.
7. Indemnización = salario base semanal × Σ semanas × porcentaje ponderado / 100 (Ley 100 de 1993, art. 37).

## 6. Correcciones frente a P6
1. Hallazgo 1 (días con DAYS sobre texto): los días salen de la resta de fechas reales, sin IFERROR que oculte errores. Controles C5 (fechas reales) y C6 (días positivos).
2. Hallazgo 2 (mes sin cero a la izquierda): no hay etiquetas de texto AAAA-MM. El mes se obtiene de la fecha con DATE(YEAR(), MONTH(), 1) y la búsqueda es exacta (MATCH tipo 0). Control C5.
3. Hallazgo 3 (periodos anteriores a 1967): un periodo que inicia antes de enero de 1967, o cuyo mes no tiene porcentaje verificado, marca ERROR (C7 y C8) y bloquea el resultado. Ya no se cuenta con 0 % en el denominador del promedio ponderado.

## 7. Porcentajes de cotización cargados (verificados en el Gestor Normativo el 11 de diciembre de 2026)
1. Abril a diciembre de 1994: 11,5 % (8 % vejez + 3,5 %). Ley 100 de 1993, arts. 20 (texto original) y 151.
2. 1995: 12,5 % (9 % + 3,5 %). 1996 a 2003: 13,5 % (10 % + 3,5 %; Ley 797 de 2003, art. 7: "continuará en el 13.5%").
3. 2004: 14,5 %. 2005: 15 %. 2006 y 2007: 15,5 %. Ley 797 de 2003, art. 7.
4. Desde 2008: 16 %. Decreto 4982 de 2007, art. 1.
5. Enero de 1967 a marzo de 1994: sin valor, PENDIENTE DE VERIFICACIÓN (régimen del ISS).

## 8. Ejemplo con datos ficticios (libro de la biblioteca)
Periodos: 2008-01-01 a 2008-12-31 con 1.000.000; 2012-01-01 a 2012-06-30 con 2.000.000; 2016-03-01 a 2016-12-31 con 2.500.000. Reclamación: 30 de junio de 2024. Resultado: 854 días, 122 semanas, salario base semanal 710.754,27, porcentaje ponderado 16 %, indemnización 13.873.923,42. El mismo resultado se obtiene con scripts/indemnizacion_sustitutiva.py.

## 9. Actualización
Un porcentaje o un índice nuevo se carga en "4 BASE DE DATOS" solo con fuente verificada, mediante scripts/construir_pen07_institucional.py, y se registra en "10 HISTORIAL".

## 10. Compatibilidad
Microsoft Excel 2016 o superior, y LibreOffice. Sin macros. Probado con LibreOffice en las pruebas automáticas (tests/test_pen07_indemnizacion_sustitutiva.py); no probado en Excel.

## 11. Limitaciones y advertencias
1. PENDIENTE: regla para periodos anteriores a 1967 y porcentajes del ISS entre 1967 y marzo de 1994.
2. PENDIENTE: serie IPC anterior a 2003 (el repositorio cubre 2003-01 a 2026-07).
3. PENDIENTE: mes de indexación (final o inicial de cada periodo), hallazgo 4 de la auditoría.
4. PENDIENTE: fuente normativa expresa del divisor 30 para el salario base semanal (convención de P6).
5. No modela semanas mínimas, régimen de transición ni regímenes especiales. Los servidores públicos territoriales pudieron ingresar al sistema hasta el 30 de junio de 1995 (Ley 100 de 1993, art. 151, parágrafo); revise esos casos.
6. PENDIENTE DE VERIFICACIÓN: incremento de semanas para mujeres del art. 9 de la Ley 797 de 2003 (sección 2, numeral 3).
7. Herramienta de apoyo: no sustituye la verificación del abogado responsable.

## 12. Cambios de la versión 1.1 frente a la 1.0
1. Texto legal verificado del art. 37 y del art. 9 en la hoja "1 MANUAL DE USO" y en este manual.
2. Tres filas informativas en "3 PARÁMETROS NORMATIVOS" (edad, semanas mínimas e incremento para mujeres, este último PENDIENTE). Las filas 2 a 5, que sí alimentan fórmulas, no cambian de posición.
3. Dos filas nuevas en "8 FUENTES OFICIALES" y una advertencia nueva en "7 INFORME".
4. Fórmulas y resultados idénticos a la versión 1.0: el ejemplo de la sección 8 da el mismo valor.
