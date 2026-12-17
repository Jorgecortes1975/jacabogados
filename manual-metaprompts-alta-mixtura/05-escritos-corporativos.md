# 05. Escritos corporativos para empresa

Conectores y técnicas por documento. Estatutos, actas, poderes y contratos societarios: Croma rues_entity_by_nit, Croma supersociedades_company, Croma supersociedades_shareholders; técnicas I2, I3, D5. Compraventa de participaciones y acuerdo de accionistas: Croma supersociedades_financial_statements, Croma supersociedades_shareholders; técnicas I4, I7, K6. Contratos de servicios, distribución y NDA: Croma rues_entity_by_nit, Croma secop_sanctions_search (cribado de contratistas del Estado); técnicas I4, G9. Políticas y respuesta a requerimientos: Croma supersociedades_relatoria_documents_search, Croma superfinanciera_regulations_search; técnicas C13, D12. Opinión legal, memorando y matriz de riesgos: Custodio list_firm_attention_items, Croma supersociedades_insolvency_processes_search; técnicas I1, I5, G2. Crisis y comunicados: Custodio list_publication_alerts; técnicas K7, I9, D10. Todas las herramientas se cargan con ToolSearch y siguen las reglas de 07-conectores.md.

Estos documentos son de empresa, no de litigio. Cada uno trae: propósito, decisión que habilita, controles, meta-prompt y estado de verificación. Las referencias normativas van marcadas PENDIENTE hasta su confirmación. Ninguna cláusula de un documento corporativo se considera apta para firma sin revisión del abogado responsable y, cuando aplique, del órgano competente de la sociedad.

## 1. Estatutos sociales

Decisión que habilita: constitución o reforma del marco societario.

Controles: objeto social determinado; capital, acciones y derechos de cada clase; órganos y mayorías; régimen de administración; causales de disolución; solución de controversias; conformidad con la norma societaria aplicable (PENDIENTE de versión vigente).

Meta-prompt. Redacta el proyecto de estatutos de [SOCIEDAD] de tipo [S.A. / S.A.S. / Ltda.] con objeto [OBJETO], capital [CAPITAL] y órganos [ÓRGANOS]. Verifica cada cláusula frente a la norma PENDIENTE. Señala las cláusulas que requieren forma especial y las que pueden generar conflicto entre socios. Entrega el texto y una tabla de decisiones que el cliente debe tomar antes de inscribir.

## 2. Acta de asamblea o junta directiva

Decisión que habilita: adopción de decisiones sociales con efectos frente a terceros.

Controles: fecha, lugar y modalidad; convocatoria con antelación y contenido; quórum verificado; mayorías; asistentes con calidad; orden del día; votación por punto; conflicto de interés declarado; firmas; anexos.

Meta-prompt. Redacta el acta de [ÓRGANO] de [SOCIEDAD] del [FECHA] con el orden del día [PUNTOS]. Verifica convocatoria, quórum y mayorías frente a la norma y los estatutos PENDIENTE. Registra cada decisión con su votación exacta y sin valoraciones. Si falta un dato de quórum o votación, marca [DATO NO SUMINISTRADO] y no presentes el acta como válida.

## 3. Poder de representación

Decisión que habilita: actuación de un tercero en nombre de la sociedad o de una persona.

Controles: identificación exacta del poderdante y del apoderado; facultades enumeradas (con las que requieren autorización expresa); vigencia; alcance territorial; legalización o apostilla si el poder se otorga en el extranjero (PENDIENTE del procedimiento vigente); firma.

Meta-prompt. Redacta el poder de [PODERDANTE] a [APODERADO] para [ACTO]. Enumera las facultades y marca las que requieren autorización expresa. Verifica la forma y la legalización PENDIENTE. No incluyas facultades no pedidas.

## 4. Contrato de compraventa de acciones o cuotas

Decisión que habilita: transferencia de participación societaria.

Controles: partes y sus calidades; número y clase de acciones o cuotas; precio y forma de pago; condiciones suspensivas; garantías de titularidad y de estados financieros con fecha de corte; indemnidades con límite y plazo; restricciones de transferencia; cumplimiento de derechos de preferencia; cierre (closing) y entregables; ley aplicable y solución de controversias.

Meta-prompt. Redacta el contrato de compraventa de [PARTICIPACIÓN] de [SOCIEDAD] por [PRECIO] con fecha de corte [FECHA]. Identifica condiciones suspensivas, declaraciones y garantías, indemnidades con límite y plazo, derecho de preferencia y lista de entregables de cierre. Cada cifra se rastrea a su fuente. Marca PENDIENTE el requisito de forma y registro.

## 5. Acuerdo de accionistas

Decisión que habilita: gobierno entre socios y reglas de salida.

Controles: objeto y límites legales; derechos de veto con lista cerrada; reglas de transferencia (arrastre, acompañamiento, preferencia); valoración y mecanismo de salida; obligaciones de no competencia; confidencialidad; solución de controversias; relación con estatutos.

Meta-prompt. Redacta el acuerdo de accionistas de [SOCIEDAD] entre [SOCIOS]. Identifica los puntos de conflicto probable entre socios y propone la redacción que los resuelve con reglas verificables. Señala cualquier pacto que deba reflejarse en estatutos para ser oponible, con marca PENDIENTE.

## 6. Contrato de prestación de servicios

Decisión que habilita: contratación de un proveedor de servicios.

Controles: objeto y alcance con entregables medibles; precio, forma y tiempos de pago; niveles de servicio; propiedad intelectual de entregables; confidencialidad; protección de datos y encargo de tratamiento; responsabilidad con tope; seguros; subcontratación; terminación; ley aplicable.

Meta-prompt. Redacta el contrato de prestación de servicios entre [CLIENTE] y [PROVEEDOR] para [SERVICIO]. Verifica que cada entregable sea medible y cada obligación tenga responsable. Redacta el tope de responsabilidad y las excepciones, la titularidad de la propiedad intelectual y el encargo de tratamiento de datos si aplica. Señala las cláusulas desequilibradas con redacción alternativa.

## 7. Contrato de distribución, agencia o suministro

Decisión que habilita: canal comercial con terceros.

Controles: exclusividad y territorio; cuotas; precio y descuentos; obligaciones de promoción; inventario y devolución; terminación con preaviso; indemnización por clientela verificada PENDIENTE; cesión; ley aplicable.

Meta-prompt. Redacta el contrato de distribución de [PRODUCTO] en [TERRITORIO] entre [PROVEEDOR] y [DISTRIBUIDOR]. Calcula el costo de terminación según las cláusulas con fecha de referencia. Identifica la exposición del proveedor a indemnización por clientela con marca PENDIENTE. Entrega redacción de preaviso y de terminación.

## 8. Acuerdo de confidencialidad (NDA)

Decisión que habilita: intercambio de información sensible antes de un negocio.

Controles: definición de información confidencial con excepciones; finalidad; personas autorizadas; plazo de vigencia y de supervivencia; devolución o destrucción; sanción; ley aplicable.

Meta-prompt. Redacta el acuerdo de confidencialidad entre [PARTE A] y [PARTE B] para [FINALIDAD]. Define la información y sus excepciones con precisión. Verifica plazo, supervivencia, devolución y solución de controversias. Señala si el acuerdo cubre datos personales y en tal caso remite al encargo de tratamiento.

## 9. Carta de intención o term sheet

Decisión que habilita: negociación previa con efectos limitados.

Controles: carácter vinculante o no vinculante de cada cláusula, con lista cerrada de las vinculantes (confidencialidad, exclusividad, costos, ley aplicable); precio indicativo; condiciones; plazo de vigencia; ausencia de obligación de contratar.

Meta-prompt. Redacta el term sheet para [OPERACIÓN] entre [PARTES]. Separa en dos listas las cláusulas vinculantes y las no vinculantes, y declara el efecto de cada una. Evita cualquier lenguaje que genere obligación de contratar no pretendida.

## 10. Política corporativa (cumplimiento, datos, conflictos de interés, anticorrupción)

Decisión que habilita: marco de control interno de la empresa.

Controles: alcance y destinatarios; principios; responsables; procedimiento de denuncia y de investigación; sanciones; revisión periódica; evidencia de cumplimiento; norma de referencia verificada.

Meta-prompt. Redacta la política de [TEMA] de [EMPRESA] para [DESTINATARIOS]. Define alcance, responsables, procedimiento y evidencia exigida. Verifica cada referencia normativa con marca PENDIENTE. Entrega la política y una matriz de implementación con fecha y responsable.

## 11. Respuesta a requerimiento de autoridad

Decisión que habilita: contestación a una entidad de control o vigilancia.

Controles: plazo verificado; pregunta por pregunta; soporte documental por respuesta; reserva de información confidencial con su fundamento; coherencia con respuestas previas; lista de documentos anexos.

Meta-prompt. Responde el requerimiento de [AUTORIDAD] con fecha [FECHA] sobre [OBJETO]. Formula la respuesta pregunta por pregunta, con su soporte documental y su fecha. Verifica el plazo con norma PENDIENTE. Identifica las respuestas que dependen de información no suministrada y las marca. No introduzcas información nueva sin soporte.

## 12. Opinión legal (legal opinion) para operación

Decisión que habilita: confianza de un tercero (banco, inversionista, contraparte) en una operación.

Controles: alcance exacto de la opinión; supuestos; calificaciones del emisor; excepciones y limitaciones; jurisdicciones cubiertas; no opinión sobre lo que no se examinó; firma del responsable.

Meta-prompt. Redacta la opinión legal sobre [OPERACIÓN] para [DESTINATARIO]. Declara el alcance, los documentos examinados con su fecha, los supuestos, las excepciones y las jurisdicciones. No opines sobre hechos o documentos que no revisaste. Marca cualquier conclusión sobre derecho extranjero como pendiente de opinión de abogado local.

## 13. Memorando de decisión al órgano de dirección

Decisión que habilita: resolución de un riesgo o de una operación por la junta o el comité.

Controles: decisión solicitada en la primera línea; antecedentes; opciones con costo, riesgo y plazo; recomendación con responsable; riesgos residuales; aprobación requerida y su mayoría; anexos.

Meta-prompt. Redacta el memorando de decisión para [ÓRGANO] sobre [DECISIÓN]. Presenta primero la decisión solicitada y la recomendación. Compara entre tres y cinco opciones con costo, riesgo, plazo y responsable. Indica la mayoría requerida para aprobar y los riesgos residuales. Máximo dos páginas más anexos.

## 14. Matriz de riesgos legales

Decisión que habilita: priorización de recursos de control y de litigio.

Controles: riesgo descrito con precisión; fuente; probabilidad cualitativa; impacto económico con rango y fecha de corte; responsable; mitigación; estado; fecha de revisión.

Meta-prompt. Construye la matriz de riesgos legales de [EMPRESA] a fecha [FECHA]. Cada riesgo tiene fuente, probabilidad cualitativa, impacto con rango, responsable, mitigación y fecha de revisión. Ordena por exposición. Ninguna cifra sin fuente; la celda vacía se marca pendiente.

## 15. Plan de respuesta a crisis legal o regulatoria

Decisión que habilita: manejo de una contingencia que puede escalar.

Controles: hecho desencadenante verificado; evaluación del alcance; notificaciones obligatorias con plazo PENDIENTE; comunicaciones coordinadas (legal, comunicación, dirección); preservación de evidencia; responsables; cronograma de 24, 72 horas y 30 días.

Meta-prompt. Diseña el plan de respuesta ante [HECHO] en [EMPRESA]. Define las primeras 24 horas: contención, preservación de evidencia, notificaciones obligatorias con norma PENDIENTE, responsables y comunicación única aprobada por legal. Diseña las 72 horas y los 30 días. No prometas resultados ni minimices el hecho en la comunicación pública.

## 16. Comunicado institucional con implicación legal

Decisión que habilita: declaración pública de la empresa sobre un hecho.

Controles: solo hechos verificados; no admisión de responsabilidad sin decisión de la dirección; no revelación de información confidencial o sujeta a reserva; coherencia con lo dicho a autoridades; tono.

Meta-prompt. Redacta el comunicado de [EMPRESA] sobre [HECHO]. Incluye solo hechos verificados y marca los que no lo están. Evita admisiones de responsabilidad no decididas y cualquier dato sujeto a reserva. Verifica coherencia con los documentos enviados a autoridades. Entrega una versión y una advertencia sobre lo que no puede decirse.
