# Adaptación colombiana de auditor-estrategico-juridico (v2.0.0)

Fuente: https://github.com/pizaniadv/auditor-estrategico-juridico (commit 812e870, clonado en modo lectura, shallow).
Licencia de la obra original: AGPL-3.0 (ejecutable) + CC BY-SA 4.0 (texto), con atribución nominal obligatoria.
La versión adaptada es una obra derivada: debe conservar esa atribución, indicar que fue modificada y distribuirse bajo las mismas licencias si se comparte o se ofrece a terceros como servicio.

## 1. Qué se cambió

| Elemento brasileño | Equivalente colombiano usado |
|---|---|
| CPC (arts. 341, 373, 336, 927, 85, 80-81) | CGP (Ley 1564 de 2012): carga de la prueba, contestación, excepciones previas, precedentes, costas, temeridad |
| CLT (arts. 818, 791-A) y CDC (art. 6º, VIII) | CST, CPT y SS; Ley 1480 de 2011 (Estatuto del Consumidor) |
| STF / STJ / TST / súmulas vinculantes | Corte Constitucional (control concreto y abstracto), Consejo de Estado (unificación, CPACA), Corte Suprema (sin doctrina probable desde la Ley 2430 de 2024), tribunales superiores |
| Repercussão geral, IRDR, IAC, casos repetitivos | Sentencias de unificación (CC y CE) y extensión de jurisprudencia (CPACA, art. 102, pendiente de verificar) |
| Prequestionamiento | Técnica del recurso (casación) y requisitos de la tutela contra providencia (C-590 de 2005, verificada) |
| Lei 8.906/1994 (EAOAB) | Ley 1123 de 2007 (disciplinario del abogado), que derogó parcialmente el Decreto 196 de 1971 |
| LGPD, Lei 13.709/2018 | Ley 1581 de 2012 y Decreto 1377 de 2013 |
| Penal económico (CP brasileño) | Ley 599 de 2000 y Ley 906 de 2004 (sistema acusatorio) |
| Alcance: penal comum, família, eleitoral, previdenciário | Penal común, familia y sucesiones, electoral y seguridad social individual |
| OAB/BA 32.472 (autor) | Se mantiene como autor de la obra original; el campo del adaptador queda pendiente |

Cambios de terminología: "Relatório" pasa a "Informe Estratégico Interno"; "Dossiê" a "Dosier de Redacción"; "peça" a "escrito"; "súmula" a "sentencia de unificación o precedente"; "julgado" a "providencia"; "advogado" a "abogado"; "juízo" a "juzgador"; "protocolar" a "radicar".

Estructura intacta: los nueve módulos A–I, los cuatro regímenes, las dos tarjas de separación, el protocolo antialucinatorio de seis reglas, el checklist y las vedaciones.

## 2. Revisión del 2026-12-11

Primera versión (commit d317373): ningún dispositivo estaba verificado.

Segunda revisión, con el Gestor Normativo de Función Pública (vía Croma) y búsqueda en fuentes secundarias identificadas:

Confirmado (existencia, vigencia y contenido citado):
- Ley 1564 de 2012 (CGP). Art. 96: el hecho no pronunciado se presume cierto. Art. 79: se presume temeridad en los casos que la norma enumera. Art. 167: carga de la prueba y distribución dinámica (fuentes secundarias). Título del art. 97: falta de contestación o contestación deficiente.
- Ley 1437 de 2011 (CPACA). Art. 88: presunción de legalidad del acto administrativo. Art. 161: requisitos previos para demandar.
- Código Sustantivo del Trabajo, art. 24: presunción de contrato de trabajo (fuentes secundarias).
- Ley 906 de 2004, art. 7: presunción de inocencia y "más allá de toda duda".
- Ley 1123 de 2007 (Código Disciplinario del Abogado): vigente; deroga parcialmente el Decreto 196 de 1971.
- Decreto 196 de 1971: parcialmente derogado (ya no es régimen general disciplinario).
- Ley 1581 de 2012 y Decreto 1377 de 2013 (reglamentario): vigentes; SIC como autoridad de vigilancia.
- Ley 1480 de 2011 (Estatuto del Consumidor): vigente; SIC como entidad de vigilancia del consumidor. Prohíbe cláusulas que inviertan la carga de la prueba en perjuicio del consumidor (no crea una inversión a favor del consumidor).
- Sentencia C-590 de 2005: requisitos generales y específicos de la tutela contra providencia judicial.
- Ley 2430 de 2024, art. 92: deroga el art. 4 de la Ley 169 de 1896 (doctrina probable) y el art. 115 de la Ley 270 de 1996.

Corregido por esta revisión:
- La doctrina probable ya no existe como categoría. El texto ya no la presenta como vinculante.
- La Ley 1480 no establece inversión de la carga a favor del consumidor. El texto lo dice ahora.
- El Decreto 196 de 1971 no es régimen general vigente. Se corrigió en 4.I y en la sección 11.

Pendiente de verificación (no se pudo confirmar el texto o el número en esta revisión):
- CGP: 78, 80, 82, 88, 97 (texto completo), 100, 133, 191, 206, 281, 318, 320, 321, 322, 331, 365, 366.
- CPACA: 102 (extensión de jurisprudencia), 164 (caducidad).
- CPT y SS: 6 (caducidad) y 167 (carga de la prueba laboral).
- Código Civil 1757 (carga de la prueba de las obligaciones).
- Ley 906 de 2004, art. 381: el texto exacto del estándar.
- Ley 1480 de 2011: artículo exacto que prohíbe las cláusulas que inviertan la carga.
- Constitución, arts. 4, 29, 53, 230, 241, 243 (citados de memoria; redacción vigente no confirmada en esta revisión).
- Acuerdo PSAA16-10554 de 2016 (agencias en derecho): vigencia actual.
- Ley 2430 de 2024: si modificó otros aspectos de la casación además del art. 4 de la Ley 169.
- Reformas laborales recientes: vigencia y régimen de transición.

Fuentes oficiales para verificar el resto: https://www.suin-juriscol.gov.co, https://www.funcionpublica.gov.co (Gestor Normativo), https://www.corteconstitucional.gov.co (relatoría), https://www.consejodeestado.gov.co, https://www.cortesuprema.gov.co y https://www.ramajudicial.gov.co.

## 3. Riesgos conocidos de la adaptación

- Los dispositivos marcados como pendientes pueden tener número o contenido equivocados. Por la regla 3 del protocolo, si un número no se confirma, la skill debe usar el instituto por extenso.
- La jerarquía de precedentes en Colombia no es idéntica a la brasileña. Tras la Ley 2430 de 2024, el valor de los pronunciamientos de la Corte Suprema debe fijarse caso por caso. Revisar la clasificación de la capa 1 con un abogado colombiano.
- Responsabilidad: la skill se presenta como insumo de trabajo; el abogado responsable firma y responde.

## 4. Pendientes para el usuario

1. Decidir el nombre público de la versión adaptada y si conserva la atribución al autor original en la cabecera (obligatorio por licencia).
2. Completar el campo "adaptado-por" del frontmatter.
3. Verificar los dispositivos pendientes de la sección 2 contra fuentes oficiales.
4. Las skills complementarias de la misma familia (antialucinacion-juridica, inferencia-jurisprudencial-mij, critica-adversarial-juridica, validacion-logica-forense, verificar-lendo-a-fonte, revision-que-sugiere, ritual-de-encerramento, handoff-de-sesion) están enlazadas en el README original pero no se extrajeron.
