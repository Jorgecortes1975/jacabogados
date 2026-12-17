# Banco de pruebas: lista de verificación

Estado: propuesta para revisión del abogado responsable. Ningún umbral de esta lista está fijado; los valores los define el abogado responsable antes de medir.

## 1. Qué ya está cubierto y qué no

1. Cubierto por pruebas automáticas (89 pruebas que no usan red, en tests_gauntlet, tests_normas, tests_jac y tests_jurisprudencia): detección de placeholders, fechas imposibles, radicados ajenos al asunto, citas discrepantes, fuentes caídas que dejan la cita pendiente y vigencia que nunca se afirma.
2. Cubierto por la prueba de aceptación `bin/jac prueba`: 8 errores sembrados en un escrito sintético, con fuentes simuladas.
3. No cubierto: calidad del análisis jurídico, comportamiento de fuentes reales (salvo `tests_jurisprudencia/test_http_real.py`, que depende de la red), y tasa de citas inventadas en escritos reales.

## 2. Requisitos antes de tocar material real

1. Autorización escrita del titular de cada documento o del cliente, para usarlo en pruebas.
2. Anonimización previa: nombres, cédulas, direcciones, números de proceso, correos y datos de salud o financieros retirados o reemplazados por marcadores. Sin datos personales en el repositorio ni en servicios externos.
3. Separación por asunto (Matter Lock): cada caso de prueba tiene su propia carpeta y su propio identificador interno; ningún documento de un asunto se mezcla con otro.
4. Ningún caso de prueba se envía a conectores externos de búsqueda sin revisar antes qué datos contiene.
5. Repositorio: el material real no se sube al repositorio. Solo se guardan los casos anonimizados que el abogado autorice expresamente.

## 3. Selección de casos

1. Distribuir los casos por rama del derecho y tipo de escrito, según el manual (03a, 03b, 04, 05). Cada rama tiene al menos un caso.
2. Incluir casos con citas correctas, casos con citas erradas y casos con citas inexistentes, en proporción que fije el abogado.
3. Incluir escritos de la firma y escritos de referencia ajenos, siempre con autorización de uso.
4. Registrar para cada caso la fecha de referencia y las normas o providencias que el escrito cita.

## 4. Construcción de la verdad de referencia

1. El abogado responsable marca, para cada cita del caso, si es correcta, errada o inexistente, con la fuente oficial consultada y la fecha de consulta.
2. Las citas que el abogado no pueda confirmar quedan como PENDIENTE, no como correctas.
3. La verdad de referencia se fija antes de ejecutar el sistema y no se modifica después para ajustarla a sus resultados.
4. Dos revisores independientes para una muestra; las diferencias se resuelven por escrito.

## 5. Ejecución

1. Ejecutar el sistema sobre cada caso con la versión registrada (commit, fecha, fuentes disponibles).
2. Registrar, por caso: fuentes que respondieron, fuentes caídas y estado que asignó cada cita.
3. Repetir la ejecución cuando una fuente cambie de disponibilidad, para ver si el resultado depende de la red.
4. Ejecutar sin conocer la verdad de referencia cuando sea posible, para evitar ajustes.

## 6. Métricas a reportar (sin umbrales fijados)

1. Citas inventadas: cita que el sistema declara verificada y que la verdad de referencia marca inexistente. Este es el indicador principal; el objetivo es cero, pero el abogado fija el criterio de aceptación.
2. Citas verificadas erradas: declaradas verificadas con fecha, número o ponente distinto al oficial.
3. Citas pendientes correctamente marcadas: pendientes que la verdad de referencia confirma como existentes o inexistentes según la fuente disponible.
4. Falsos positivos: errores marcados donde el escrito es correcto.
5. Errores de fecha, radicado o placeholder no detectados.
6. Tiempo y costo por caso, si son relevantes para la decisión de uso.

Cada métrica se informa con el número de casos y de citas en que se calcula. No se redondea a favor del sistema.

## 7. Criterios de decisión

1. Antes de la prueba, el abogado define por escrito qué resultado habilita un uso, cuál lo limita y cuál lo impide.
2. Una cita inventada en cualquier caso impide el uso sin revisión humana completa hasta que se analice su causa.
3. Los resultados se presentan con sus limitaciones: pocas ramas, pocos casos, fuentes simuladas o caídas.

## 8. Registro y trazabilidad

1. Un registro por ejecución con versión, fecha, fuentes, casos usados (identificador interno, no nombre) y resultados.
2. Los resultados se guardan en un archivo fechado; los anteriores no se sobrescriben.
3. Cualquier cambio en el sistema después de la prueba reinicia la medición para los casos afectados.

## 9. Lo que esta lista no resuelve

1. No mide la calidad del análisis ni la estrategia; eso requiere revisión profesional por casos.
2. No sustituye la revisión del abogado responsable antes de usar un escrito.
3. No demuestra que las fuentes oficiales estén completas ni actualizadas.
