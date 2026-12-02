# Auditoría de plantillas pensionales P1 a P10-MC

Nota de nomenclatura (confirmada el 2 de diciembre de 2026): la P10 de intereses de mora en cotizaciones se denomina P10-MC. La plantilla de cotizaciones omisas es P10-OM. La plantilla de salario básico deflactado es P10B y su lógica se consolida con P4. Ver casos/auditoria_plantillas_bonos_rai_y_ibl.md.

Fecha de corte: 2 de diciembre de 2026. Estado: revisión estática; no se modificó ninguna plantilla ni fórmula en esta ronda.

## 1. Alcance y método

1. Plantillas recibidas: P1, P1A, P2, P3, P4, P5, P6, P7, P9 y P10-MC. No se recibió la P8.
2. Método: lectura de fórmulas y valores con openpyxl, extracción de módulos VBA con oletools (análisis estático). No se ejecutaron macros ni se abrieron en Excel.
3. Advertencia de titularidad: todas las plantillas llevan aviso de propiedad de un tercero (editor) y prohibición de reproducción. El repositorio no debe contener copias de los archivos .xlsm ni del código VBA. Cualquier versión que se entregue debe ser obra original construida con fórmulas y con las fuentes oficiales citadas en este documento.
4. Estándar de cita: solo se marca como verificada una norma cuyo texto se leyó en fuente oficial (Gestor Normativo de Función Pública, relatoría de la Corte Constitucional, Senado o DAPRE). Lo que se leyó solo en fuente secundaria aparece como pendiente.

## 2. Inventario

| Plantilla | Tema | Hojas | Módulos VBA | Estado de la revisión |
|---|---|---|---|---|
| P1 | Retroactivo pensional a salario mínimo | PH, IMP, IPC | 6 | Hallazgos registrados |
| P1A | Retroactivo a salario mínimo indexado o incremento 14 % / 7 % | PH, IPC, INCR | 7 | Hallazgos registrados |
| P2 | Retroactivo con salario superior al mínimo | PH, IMP, IPC, INCR | 8 | Hallazgos con fórmulas erróneas |
| P3 | IBL de los últimos 10 años o del tiempo faltante | CALCULO-IPC, DATOS, IPC | 4 | Hallazgos registrados |
| P4 | IBL de toda la vida laboral | CALCULO-IPC, IPC, DATOS | 5 | Hallazgos registrados |
| P5 | Intereses de mora en pensiones | IMP | 4 | Hallazgos con fórmulas erróneas |
| P6 | Indemnización sustitutiva de pensión | CALCULO-IPC, IPC, Hoja3 | 4 | Pendiente de texto del art. 37 Ley 100 |
| P7 | Retroactivo de diferencias en reliquidación | PH, IMP, IPC, INCR | 8 | Hallazgos registrados |
| P9 | Tasa de reemplazo Ley 797 de 2003 | Hoja1 | 4 | Fórmula verificada; condiciones pendientes |
| P10-MC | Intereses de mora en cotizaciones | Entrada de Datos, Tabla Intereses, Liquidación | 8 | Hallazgos con fórmulas erróneas |

## 3. Parámetros legales verificados en texto oficial

1. Ley 100 de 1993, art. 14 (Gestor Normativo de Función Pública, texto con fecha de modificación 25/02/2025): las pensiones se reajustan cada 1 de enero según la variación del IPC certificado por el DANE. Las pensiones iguales al salario mínimo se reajustan con el mismo porcentaje en que se incremente ese salario. Estado: vigente en el texto consultado.
2. Ley 100 de 1993, art. 21 (mismo texto oficial): el ingreso base de liquidación es el promedio de los 10 años anteriores al reconocimiento, o de todo el tiempo si es menor, para invalidez y sobrevivencia, actualizado con el IPC del DANE. La opción de toda la vida laboral exige, como mínimo, 1.250 semanas cotizadas y que el resultado sea superior al del sistema de 10 años. Estado: vigente en el texto consultado.
3. Ley 100 de 1993, art. 141 (mismo texto oficial): en caso de mora en el pago de mesadas, la entidad paga, además de la obligación, la tasa máxima de interés moratorio vigente en el momento en que se efectúe el pago. Estado: vigente en el texto consultado.
4. Ley 797 de 2003, art. 10 (Gestor Normativo y Senado): a partir de 2005, por cada 50 semanas adicionales a las mínimas, el porcentaje aumenta 1,5 % del IBL; el valor total no puede superar el 80 % del IBL ni ser inferior a la pensión mínima; la tasa base sigue la fórmula r = 65,50 − 0,50 s, donde s es el número de salarios mínimos del IBL. Estado: fórmula y tope verificados; el umbral de aplicación de la fórmula (desde qué nivel de IBL) requiere el texto completo de la norma y no se confirmó.
5. Corte Constitucional, sentencia C-083 de 2019 (relatoría oficial, extracto): confirma el aumento de 1,5 % por cada 50 semanas adicionales previsto en el inciso final del art. 10 de la Ley 797.
6. Decreto 0159 de 19 de febrero de 2026 (DAPRE, listado oficial de decretos de febrero de 2026): "por el cual se fija transitoriamente el salario mínimo mensual legal del año 2026". Estado: existencia y carácter transitorio verificados. El valor de 1.750.905 proviene de fuentes secundarias (prensa y redes profesionales) y debe confirmarse en el texto del decreto. Una fuente secundaria menciona una demanda de nulidad contra este salario; no se verificó y debe revisarse antes de usar el valor en una liquidación.
7. Sentencia SU-140 de 2019 (relatoría oficial de la Corte Constitucional, extracto): unifica la discusión sobre el incremento pensional del 14 % por cónyuge o compañero a cargo y del 7 % por hijos, previstos en el art. 21 del Decreto 758 de 1990, y la prescripción de ese derecho. El extracto consultado indica que el problema jurídico parte de si las pensiones causadas después de la Ley 100 de 1993 o del Acto Legislativo 01 de 2005 tienen derecho a esos incrementos. La regla resolutiva completa no se leyó en esta revisión. Estado: pendiente de la parte resolutiva.

## 4. Hallazgos por plantilla

### P1. Retroactivo pensional a salario mínimo

1. La hoja IPC contiene salarios mínimos (SMMLV), no el índice de precios. Su encabezado A1 dice "ANO-MES/ IPC". El nombre de la hoja induce a error y puede llevar a usar la tabla como IPC.
2. Las celdas B419 (2026-10) y B420 (2026-11) están vacías, mientras que B421 (2026-12) tiene valor. Los meses intermedios quedan sin dato y la búsqueda LOOKUP devuelve un valor vacío para esos meses.
3. La columna I de PH aplica a todos los meses el salario mínimo del año final (H14 × H13). La diferencia de cada mes se calcula contra ese valor final. Esa lógica equivale a reliquidar a salario mínimo actual y no está demostrada con fuente verificada. Riesgo alto. Requiere jurisprudencia de la Corte Suprema (Sala Laboral) o del Consejo de Estado sobre el momento en que se debe el ajuste.
4. La descripción legal de la hoja (B535) cita arts. 48 CN, 14 y 35 de la Ley 100. El art. 14 está verificado. Los arts. 35 y 48 CN no se leyeron en esta revisión.
5. El descuento del 4 % por salud sobre el retroactivo (I530) no tiene fuente en la plantilla. Pendiente.

### P1A. Retroactivo a salario mínimo indexado o incremento 14 % / 7 %

1. Las hojas IPC e INCR contienen salarios mínimos con encabezado "IPC". Mismo problema de nomenclatura que P1.
2. La columna C de INCR (C2 = B2 × 96 %) no tiene ninguna referencia en el libro (cero referencias a INCR!C). Es código muerto o un resto de una versión anterior. No se usa en el cálculo y debe documentarse antes de eliminarlo.
3. La plantilla toma como base del incremento el salario mínimo del mes (J = INCR × K14) y lo indexa con el IPC (L = I/H × J). El método coincide con el art. 14 para pensiones de salario mínimo, pero no se verificó para incrementos sobre pensiones superiores al mínimo.
4. La hoja cita las sentencias SU-140 de 2019 y SL-2334 de 2019 para la vigencia del incremento. SU-140 de 2019 se verificó parcialmente (sección 3, numeral 7). SL-2334 de 2019 no se verificó. Pendiente.

### P2. Retroactivo con salario superior al mínimo

1. Celdas O15 y O16 contienen #REF! (referencias rotas): O15 = LOOKUP(#REF!, ...) y O16 = #REF! − O15. Son fórmulas auxiliares de error que no deben estar en una plantilla entregable.
2. Celda I21 usa LOOKUP sobre IPC!$A$2:$A$1100 con IPC!$B$2:$B$1000. Los dos rangos tienen longitudes distintas. Corregir para usar el mismo tamaño en ambos vectores.
3. IMP!F19 = (E11 − E12) × 12 + G11 cuenta mal los meses de mora. Ejemplo: desde 06/2020 hasta 11/2026 da 6 × 12 + 11 = 83 meses. El conteo inclusivo correcto es (2026 − 2020) × 12 + (11 − 6) + 1 = 78 meses. La diferencia es de 5 meses sobre cada mesada. Error verificado por aritmética; la corrección depende de la convención de mora por mes (ver pendientes).
4. La tasa de interés (H13) se toma de la tabla J/K de IMP y se divide entre 100. No se verificó si la tabla es anual o mensual. Como G19 = mesada × tasa × meses, la unidad de la tasa es decisiva.
5. D19 (mesada) está fijada en 0 y las demás mesadas se copian desde ahí. Es una entrada del usuario, no un error, pero debe quedar resaltada.

### P3. IBL de los últimos 10 años o del tiempo faltante

1. Verificado: el IBL de 10 años (art. 21) y la regla de tiempo inferior para invalidez y sobrevivencia.
2. El cálculo L = I × (J/K) actualiza cada ingreso con IPC final / IPC inicial, y N = L × H / H158 pondera por días. El método es coherente con el art. 21.
3. La celda P8 contiene el valor fijo 4 sin explicación. Pendiente de explicación.
4. La plantilla no tiene control para impedir un rango superior a 10 años en el modo de 10 años. El título dice "Liquida de 1 a 10 años"; sin validación, el usuario puede ingresar más años sin aviso.
5. La serie IPC de la hoja cubre el periodo que debe compararse con el IPC DANE. El repositorio solo tiene la serie DANE 2003–2026. Antes de 2003 no hay fuente verificada en el repositorio.

### P4. IBL de toda la vida laboral

1. Verificado: la opción de toda la vida exige 1.250 semanas como mínimo y que el resultado sea superior (art. 21, inciso 2).
2. La plantilla no controla el mínimo de 1.250 semanas. Un usuario con menos semanas puede obtener un IBL que la norma no permite. Requiere validación.
3. La columna C de DATOS (incrementos anuales desde 1950) no indica su fuente. Los datos anteriores a 2003 no se pueden verificar con la serie del repositorio. Pendiente.
4. M8 = J8 × H8 / H$502 usa un total fijo en la fila 502. Si se insertan filas, el total queda mal referenciado.

### P5. Intereses de mora en pensiones

1. IMP!F19 = (G11 − G12) × 12 + H11 tiene el mismo error de conteo que P2: no cuenta el mes inicial. Corrección pendiente de la misma convención.
2. La tabla de tasas (K22:L) guarda valores como texto con coma decimal, por ejemplo "3,70" en 1992-01. Una búsqueda numérica sobre ese texto falla o devuelve valores incorrectos. Convertir a número con punto decimal.
3. Verificado: la tasa es la máxima vigente al momento del pago (art. 141). La plantilla aplica una sola tasa a todos los meses, lo que es coherente con el texto, siempre que la tasa sea la de la fecha de pago.
4. La unidad de la tasa (anual o mensual) no se verificó contra la tabla de Superfinanciera. Si la tabla es anual y G19 = mesada × tasa × meses se usa sin dividir entre 12, el resultado queda multiplicado por 12. Riesgo alto. Requiere confirmar la tasa de referencia antes de cualquier corrección.

### P6. Indemnización sustitutiva de pensión

1. La hoja IPC tiene dos series en columnas distintas: A/B (índice mensual) y C/D (otra serie), y la columna H, sin encabezado. Las fórmulas J y M/N usan rangos distintos (A122:A820 con H122:H820; C2:C950 con D2:D950). Confirmar qué serie corresponde a cada uso.
2. La celda C5 de Hoja3 contiene 456 fijo; P8 divide entre H$455 (fila fija). Si cambian las filas, el denominador queda mal.
3. El art. 37 de la Ley 100 no se leyó completo en esta revisión (la consulta devolvió solo el art. 21). Sin ese texto no se puede validar la fórmula de la indemnización. Pendiente.
4. La nota V8 permite cambiar manualmente el porcentaje de cotización para afiliados del régimen subsidiado. Verificar la base normativa antes de permitirlo.

### P7. Retroactivo de diferencias en reliquidación

1. Misma arquitectura que P2. Requiere la corrección de conteo de meses si se usa IMP.
2. O14 = CONCATENATE(L12, "-", B14) concatena una etiqueta de texto ("MESADA RECONOCIDA O PAGADA") en lugar de una fecha de pago. El resultado es una cadena sin sentido.
3. O13 = (L13 / O12) × 0,5 usa el factor 0,5 sin explicación ni fuente. Pendiente de justificación o eliminación.
4. La tabla U/V/W (valores 2003-1000 a 2003-1400 con incrementos de 50) está fijada en valores que no se verificaron.
5. La hoja INCR contiene variaciones mensuales desde 1971 (B2 = 0,1403) bajo un encabezado "IPC". Son porcentajes, no un índice. Mismo problema de nomenclatura.

### P9. Tasa de reemplazo Ley 797 de 2003

1. Verificado: r = 65,50 − 0,50 s (art. 10 Ley 797) y el tope del 80 %.
2. Verificado: 1,5 % por cada 50 semanas adicionales (art. 10 Ley 797; C-083/19).
3. La plantilla aplica la fórmula a todo el IBL. Falta confirmar desde qué nivel de IBL se aplica la reducción (el texto completo del art. 10 debe leerse para cerrar este punto).
4. La cabecera (B2) cita la "sentencia 3501/2022 de la Corte Suprema, que ordena contabilizar las semanas por encima de las 1.800 y hasta un tope del 80 %". No se verificó. Pendiente y de alto impacto, porque cambia el cálculo para afiliados con más de 1.800 semanas.
5. La constante 65,5 está fijada en la fórmula (G13). Aceptable si se documenta, pero no debe estar oculta en la fórmula.

### P10-MC. Intereses de mora en cotizaciones

1. Tabla Intereses, fila abril de 2021: I = 23,965 (EA) y J = 0,06566 % diario. La hoja Liquidación muestra una tasa diaria de 0,11682 % para ese mismo mes. Los valores no son reproducibles desde la tabla de la misma plantilla. Riesgo alto de error en el resultado.
2. La tasa de mora se calcula como I = 1,5 × corriente − 2 (columna I). El factor 1,5 es el tope de usura (art. 884 C. Co.), pero el "−2" no aparece en fuente verificada. Pendiente de la norma que lo fije.
3. La columna G (tasa de interés bancario corriente) está en 11 fijo en las filas de 1960. Hay que verificar cada año contra la certificación de la Superfinanciera antes de usar la tabla.
4. La hoja Liquidación convierte la tasa efectiva en nominal con TNA = [(1 + EA)^(1/12) − 1] × 12. Esa es la conversión que el proyecto rechazó para intereses sobre capital (decisión de conversión de tasas). Su aplicación a intereses de cotizaciones debe justificarse con el decreto que rige esos intereses; el documento cita el Decreto 1833 de 2016, art. 2.2.3.3.1, y ese texto no se verificó.
5. La tabla de SMMLV de 2024 a 2026 coincide con P1. El valor de 2026 queda sujeto a lo indicado en la sección 3, numeral 6.

## 5. Pendientes de verificación (no se cambian valores hasta cerrarlos)

1. Texto completo del art. 37 de la Ley 100 de 1993 (indemnización sustitutiva), P6.
2. Texto de los arts. 35 y 48 de la Constitución, según cita de P1.
3. Texto de los arts. 142 de la Ley 100 y del Acto Legislativo 01 de 2005 sobre mesadas 13 y 14 y el tope de tres salarios mínimos. Afecta P1, P1A y P7.
4. Parte resolutiva de la SU-140 de 2019 y sentencia SL-2334 de 2019, P1A.
5. Sentencia 3501 de 2022 de la Corte Suprema, P9. No verificada.
6. Texto completo del art. 10 de la Ley 797 de 2003 sobre el umbral de la fórmula r = 65,5 − 0,5 s, P9.
7. Texto del Decreto 0159 de 2026 y del valor oficial del salario mínimo de 2026, y verificación de la demanda de nulidad reportada. Afecta todas las plantillas con 2026.
8. Salarios mínimos de 1992 a 2023 de las tablas de las plantillas: los decretos no se verificaron uno a uno.
9. Serie IPC del DANE anterior a 2003. El repositorio solo tiene 2003–2026 verificada.
10. Fuente de la columna de incrementos anuales desde 1950 (P4) y del factor 0,5 y del valor 4 (P7 y P3).
11. Art. 884 y 886 del Código de Comercio y Decreto 1833 de 2016, art. 2.2.3.3.1, para intereses de mora en cotizaciones y la composición de la tasa, P10-MC.
12. Convención de conteo de meses de mora (mes de inicio incluido o no), que decide la corrección de P2, P5 y P7.

## 6. Decisiones y riesgos

1. Riesgo de titularidad (alto): las plantillas son obra de un tercero con reserva de derechos. Mantener fuera del repositorio los .xlsm y el código VBA. Verificar que no existan copias en el historial de git antes de publicar el repositorio.
2. Riesgo de cálculo (alto): P1, P1A y P7 aplican el salario mínimo del año final a todos los meses (P1) o usan un factor fijo sin fuente (P7). No deben usarse en un expediente hasta cerrar el pendiente 3 de la sección 5.
3. Riesgo de tasa (alto): P5 y P10-MC dependen de la unidad de la tasa y de la conversión. Una tasa anual usada como mensual multiplica el resultado por 12. No usar sin revisar la tabla.
4. Riesgo de conteo (medio): el error de meses en P2, P5 y P7 subestima o sobrestima la mora según el caso (ejemplo verificado: 83 frente a 78 meses).
5. Riesgo de vigencia (medio): el salario mínimo de 2026 es transitorio y puede ser objeto de demanda. Confirmar antes de cada liquidación que use 2026.
6. Opción recomendada: reconstruir solo las plantillas con parámetros verificados (P9 primero, porque su fórmula ya está confirmada; luego P3 con el control de 10 años) y dejar P1, P1A, P2, P5, P6, P7 y P10-MC en estado "pendiente de verificación" hasta cerrar los pendientes.

## 7. Acciones en orden

1. Obtener el texto del Decreto 0159 de 2026 y confirmar el salario mínimo de 2026.
2. Leer el art. 37 de la Ley 100 (P6) y los arts. 142 de la Ley 100 y del Acto Legislativo 01 de 2005 (P1, P1A, P7).
3. Confirmar la tasa de referencia de Superfinanciera (unidad anual o mensual) para P5 y la tabla de P10-MC.
4. Acordar con el abogado responsable la convención de conteo de meses de mora (sección 5, numeral 12).
5. Con esas confirmaciones, construir versiones de fórmulas (sin macros) y pruebas con casos sintéticos, empezando por P9 y P3.
6. Documentar en cada versión la fuente de cada parámetro y la fecha de verificación.

## 8. Documentos o pruebas necesarios

1. Resolución de reconocimiento de la pensión y certificación de semanas cotizadas (P3, P4 y P9).
2. Historia laboral y certificación de IBC por periodo (P3, P4).
3. Certificación de la mesada pagada y de la fecha efectiva de pago (P2, P5, P7).
4. Sentencia o acto administrativo que ordena el reajuste o el incremento (P1A, P7).
5. Certificación de la tasa de interés bancario corriente de la Superfinanciera por mes (P5, P10-MC).
