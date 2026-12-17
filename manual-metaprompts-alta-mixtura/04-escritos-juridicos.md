# 04. Escritos jurídicos: judiciales, administrativos y de asesoría

Conectores y técnicas por escrito. Demanda, contestación y excepciones: Custodio get_matter, Custodio get_timeline, Croma pjud_civil_court_rulings_search; técnicas A1, A3, C1, C7. Tutela: Croma corte_constitucional_rulings_search, Croma corte_constitucional_ruling; técnicas B6, H4, C11. Derecho de petición: Croma funcion_publica_norm; técnicas D3, K2. Recursos: Croma pjud_*_rulings_search o Croma consejo_estado_rulings_search, Custodio get_deadline_rules; técnicas A6, C6. Alegato de conclusión: Custodio get_timeline, Olivialegal documentos_leer; técnicas C4, C7. Concepto jurídico: Croma funcion_publica_norm, Croma dian_doctrina_search cuando aplique; técnicas H6, D10. Revisión o casación: Croma corte_suprema_rulings_search, Croma consejo_estado_rulings_search; técnicas H2, C6. Medida cautelar: Croma samai_rulings_search, Croma pjud_civil_court_rulings_search; técnicas G2, K4. Todas las herramientas se cargan con ToolSearch y siguen las reglas de 07-conectores.md.

Cada escrito trae: finalidad, requisitos de forma que deben verificarse, estructura, control específico y meta-prompt. Los requisitos formales y los términos quedan PENDIENTE hasta confirmar su fuente en la norma vigente. Los meta-prompts se ejecutan con el motor maestro (01).

## 1. Demanda civil o general

Requisitos a verificar: artículo 82 y siguientes del Código General del Proceso, Ley 1564 de 2012 (existencia VERIFICADA; texto PENDIENTE). Juez competente, partes con identificación y domicilio, pretensiones determinadas o determinables, hechos numerados, fundamentos de derecho, pruebas, juramento estimatorio cuando proceda, dirección de notificaciones y anexos.

Estructura: encabezado y competencia; partes; pretensiones principales y subsidiarias con verbo en infinitivo; hechos numerados por cronología; fundamentos de derecho con normas citadas por número, año y artículo confirmado; pruebas y anexos; notificaciones; firma.

Control específico: cada pretensión tiene al menos un hecho y una prueba que la sostienen (matriz A3); el juramento estimatorio cuadra con la cuantía; no hay hechos de otros asuntos; la conciliación previa, si se exige, está documentada.

Meta-prompt. Redacta la demanda [TIPO] de [PARTE] contra [CONTRAPARTE] ante [JUEZ]. Entrega primero el test de suficiencia (competencia, cuantía, legitimación, procedibilidad, caducidad o prescripción con cómputo). Si el test falla, detente con diagnóstico. Si pasa, redacta con hechos numerados por cronología, pretensiones verificables, fundamentos con normas marcadas, matriz de pruebas y anexos. Marca [PENDIENTE DE VERIFICACIÓN] cada artículo y cada providencia no confirmados. Termina con control de congruencia y estado.

## 2. Contestación de demanda y excepciones

Requisitos a verificar: término de contestación y forma de proponer excepciones previas y de mérito en el Código General del Proceso (PENDIENTE de término por clase de proceso).

Estructura: pronunciamiento sobre cada hecho (aceptado, negado, no le consta, parcialmente cierto), con precisión; excepciones previas; excepciones de mérito con su fundamento; objeciones al juramento estimatorio si aplica; pruebas; llamamientos o demanda de reconvención si procede.

Control específico: ningún hecho queda sin pronunciamiento; la negación es motivada; la excepción tiene hechos que la sostienen; la reconvención cumple los mismos requisitos de demanda.

Meta-prompt. Contesta la demanda [REFERENCIA] en nombre de [DEMANDADO]. Para cada hecho numerado, clasifica la respuesta (aceptado, negado, no le consta, parcialmente cierto) con su razón documental. Propone excepciones previas y de mérito, cada una con su fundamento y su prueba, y descarta las que no tienen soporte, explicando por qué. Calcula el término de contestación desde la notificación verificada con norma PENDIENTE. Entrega matriz de riesgos y estado.

## 3. Acción de tutela

Requisitos a verificar: Decreto 2591 de 1991 (existencia VERIFICADA; artículo 14 texto PENDIENTE); Constitución, artículo 86 (texto PENDIENTE).

Estructura: encabezado dirigido al juez; datos del accionante y del accionado; derechos fundamentales vulnerados o amenazados; hechos numerados; procedencia (subsidiariedad e inmediatez); pretensiones concretas; pruebas; juramento de no duplicidad; notificaciones; firma.

Control específico: el derecho fundamental se identifica con su artículo constitucional; la subsidiariedad se argumenta, no se afirma; la pretensión puede ejecutarse por el juez.

Meta-prompt. Redacta una tutela en nombre de [ACCIONANTE] contra [ACCIONADO] por la vulneración de [DERECHO] derivada de [HECHO]. Verifica procedencia: legitimación, inmediatez, subsidiariedad, existencia de otro medio y perjuicio irremediable si aplica. Redacta con hechos numerados, derecho afectado, fundamentos marcados, pretensión ejecutable y juramento de no duplicidad. Declara la jurisprudencia de procedencia a verificar en relatoría.

## 4. Derecho de petición

Requisitos a verificar: Ley 1755 de 2015 (existencia VERIFICADA; artículos de requisitos y de plazos PENDIENTES de texto).

Estructura: autoridad destinataria; identificación del peticionario; objeto concreto de la petición formulada como preguntas o solicitudes precisas; fundamentos; anexos; dirección de respuesta; firma.

Control específico: cada solicitud es una pregunta o pedido verificable; no se mezcla un pedido con una queja; el plazo de respuesta y su consecuencia están marcados PENDIENTE.

Meta-prompt. Redacta un derecho de petición ante [AUTORIDAD] sobre [OBJETO]. Formula cada solicitud como pedido verificable y numerado. Incluye fundamentos normativos marcados, anexos y plazo de respuesta marcado PENDIENTE. Prepara la ruta de seguimiento y la siguiente actuación si no hay respuesta, con su fundamento PENDIENTE.

## 5. Recurso de reposición, apelación y queja

Requisitos a verificar: oportunidad (término desde la notificación, PENDIENTE por tipo de providencia y norma), sustentación, efectos (suspensivo o devolutivo), y procedencia por clase de providencia.

Estructura: identificación de la providencia recurrida, fecha y notificación; decisión que se impugna; error concreto, con el punto de la providencia citado literalmente; agravio que causa; petición concreta (revocar, modificar, reponer); pruebas o argumentos nuevos si son admisibles.

Control específico: cada error corresponde a un punto de la providencia; el agravio no es genérico; la petición es alternativa cuando procede; el término está calculado con acto inicial verificado.

Meta-prompt. Redacta el recurso [TIPO] contra [PROVIDENCIA] de fecha [FECHA], notificada el [FECHA]. Verifica procedencia, oportunidad y efecto. Identifica cada error con cita literal de la providencia, el agravio que causa y la petición concreta. Descarta los argumentos que no sean procedentes en esa etapa, explicando por qué. Marca PENDIENTE el término y la norma.

## 6. Alegato de conclusión

Requisitos a verificar: oportunidad y forma según el proceso (PENDIENTE).

Estructura: tesis en la primera frase; qué debía probarse; qué quedó probado y con qué prueba; qué no quedó probado; normas aplicadas; respuesta a los argumentos de la contraparte; petición final.

Control específico: cada hecho acreditado tiene su prueba concreta; cada hecho no acreditado se reconoce y se explica por qué no altera la decisión.

Meta-prompt. Redacta el alegato de conclusión en [PROCESO] para [PARTE]. Clasifica cada hecho de la demanda y la contestación en acreditado, no acreditado o controvertido, con la prueba concreta. Refuta los argumentos de la contraparte con hechos o normas, no con descalificaciones. Cierra con la petición. Declara la norma de oportunidad a verificar.

## 7. Concepto jurídico

Requisitos a verificar: ninguno formal, pero debe declarar su alcance, sus supuestos y su estado de verificación.

Estructura: pregunta formulada con precisión; respuesta corta en la primera línea; hechos supuestos; marco normativo con estado de verificación; análisis; escenarios con probabilidad cualitativa; riesgos; recomendación; límites del concepto.

Control específico: la respuesta responde exactamente la pregunta; los supuestos son explícitos; el concepto no se presenta como opinión definitiva sin revisión del abogado responsable.

Meta-prompt. Emite concepto sobre [PREGUNTA] para [CLIENTE]. Responde primero la pregunta en una frase. Declara los supuestos de hecho y los que no pueden confirmarse. Analiza el marco normativo con su estado de verificación. Presenta escenarios con probabilidad cualitativa y su condición. Entrega recomendación con responsable. Cierra con los límites del concepto y la verificación pendiente.

## 8. Recurso de revisión o de casación

Requisitos a verificar: causales, término, cuantía o interés para recurrir, y forma de la demanda de casación (PENDIENTE de norma vigente).

Estructura: identificación de la providencia; causales invocadas con su fundamento; demostración de cada causal con la prueba; petición.

Control específico: cada causal invocada tiene su demostración; ninguna causal se invoca por omisión de la ley sin especificarla.

Meta-prompt. Analiza la viabilidad de [RECURSO] contra [PROVIDENCIA]. Verifica cada requisito de procedencia con norma PENDIENTE. Para cada causal, indica si está o no demostrada con la prueba disponible. Redacta la sustentación solo para las causales procedentes y explica las que se descartan.

## 9. Solicitud de medida cautelar

Requisitos a verificar: norma de medidas en la jurisdicción correspondiente (PENDIENTE), apariencia de buen derecho, urgencia o perjuicio, caución si se exige.

Estructura: medida solicitada y bien jurídico protegido; apariencia de buen derecho con la prueba; perjuicio que se evita; proporcionalidad; caución propuesta; petición.

Control específico: la medida es proporcional y ejecutable; la urgencia tiene fecha; la caución está calculada o se marca pendiente.

Meta-prompt. Redacta la solicitud de medida cautelar [TIPO] para [PARTE] dentro de [PROCESO]. Analiza apariencia de buen derecho, perjuicio y proporcionalidad con la prueba disponible. Declara lo que no está acreditado todavía. Propone caución con su cálculo o con marca pendiente. Verifica la norma PENDIENTE.
