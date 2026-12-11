# Adaptación colombiana de auditor-estrategico-juridico (v2.0.0)

Fuente: https://github.com/pizaniadv/auditor-estrategico-juridico (commit 812e870, clonado en modo lectura, shallow).
Licencia de la obra original: AGPL-3.0 (ejecutable) + CC BY-SA 4.0 (texto), con atribución nominal obligatoria.
La versión adaptada es una obra derivada: debe conservar esa atribución, indicar que fue modificada y distribuirse bajo las mismas licencias si se comparte o se ofrece a terceros como servicio.

## 1. Qué se cambió

| Elemento brasileño | Equivalente colombiano usado |
|---|---|
| CPC (arts. 341, 373, 336, 927, 85, 80-81) | CGP (Ley 1564 de 2012): carga de la prueba, contestación, excepciones previas, precedentes, costas, temeridad |
| CLT (arts. 818, 791-A) y CDC (art. 6º, VIII) | CST, CPT y SS; Ley 1480 de 2011 (Estatuto del Consumidor) |
| STF / STJ / TST / súmulas vinculantes | Corte Constitucional (control concreto y abstracto), Consejo de Estado (unificación, CPACA), Corte Suprema (doctrina probable), tribunales superiores |
| Repercussão geral, IRDR, IAC, casos repetitivos | Sentencias de unificación (CC y CE), extensión de jurisprudencia (CPACA), doctrina probable (Ley 169 de 1896) |
| Prequestionamiento | Técnica del recurso (casación) y requisitos de la tutela contra providencia (C-590 de 2005) |
| Lei 8.906/1994 (EAOAB) | Decreto 196 de 1971 y Ley 1123 de 2007 (disciplinario del abogado) |
| LGPD, Lei 13.709/2018 | Ley 1581 de 2012 y Decreto 1377 de 2013 |
| Penal económico (CP brasileño) | Ley 599 de 2000 y Ley 906 de 2004 (sistema acusatorio) |
| Alcance: penal comum, família, eleitoral, previdenciário | Penal común, familia y sucesiones, electoral y seguridad social individual |
| OAB/BA 32.472 (autor) | Se mantiene como autor de la obra original; el campo del adaptador queda pendiente |

Cambios de terminología: "Relatório" pasa a "Informe Estratégico Interno"; "Dossiê" a "Dosier de Redacción"; "peça" a "escrito"; "súmula" a "sentencia de unificación o precedente"; "julgado" a "providencia"; "advogado" a "abogado"; "juízo" a "juzgador"; "protocolar" a "radicar".

Estructura intacta: los nueve módulos A–I, los cuatro regímenes, las dos tarjas de separación, el protocolo antialucinatorio de seis reglas, el checklist y las vedaciones.

## 2. Qué NO se verificó

No se consultó ninguna fuente oficial durante esta adaptación. Ninguno de los artículos de la lista de la sección 3 fue confirmado contra SUIN Juriscol, Función Pública, la relatoría de la Corte Constitucional, el Consejo de Estado, la Corte Suprema o la Rama Judicial. Los números se dan de memoria del derecho colombiano y deben tratarse como pendientes hasta su verificación.

Fuentes oficiales para verificar: https://www.suin-juriscol.gov.co (normas), https://www.funcionpublica.gov.co (normas), https://www.corteconstitucional.gov.co (relatoría), https://www.consejodeestado.gov.co, https://www.cortesuprema.gov.co y https://www.ramajudicial.gov.co.

## 3. Lista de dispositivos a verificar antes de usar la skill

Marcados en el SKILL.md como "verificar":

- CGP: 78 (deberes de partes y apoderados), 79 y 80 (temeridad y sanciones), 82 (requisitos de la demanda), 88 (acumulación de pretensiones), 96 (contestación), 97 (consecuencias de la no contestación), 100 (excepciones previas), 133 (nulidades), 167 (carga de la prueba y distribución dinámica), 191 (confesión), 206 (juramento estimatorio), 281 (congruencia), 318 (reposición), 320 y 321 (apelación), 322 (sustentación), 331 (súplica), 365 y 366 (costas y liquidación).
- CPACA (Ley 1437 de 2011): 88 (presunción de legalidad), 102 (extensión de jurisprudencia), 161 (requisitos de procedibilidad), 164 (caducidad).
- CPT y SS: 6 (caducidad), 167 (carga de la prueba).
- CST: 24 (presunción de contrato de trabajo), 151 (prescripción).
- Código Civil 1757 (carga de la prueba de las obligaciones), Constitución art. 29, 53, 243 (verificar redacción vigente).
- Ley 906 de 2004: 7 (presunción de inocencia), 381 (estándar de condena).
- Ley 1480 de 2011: artículo que regula la inversión de la carga de la prueba.
- Ley 1581 de 2012 y Decreto 1377 de 2013: alcance del deber de minimización.
- Ley 169 de 1896, art. 4 (doctrina probable).
- Acuerdo PSAA16-10554 de 2016 (tarifas de agencias en derecho): vigencia actual.
- Sentencia C-590 de 2005 (requisitos de la tutela contra providencia): confirmar cita.
- Decreto 196 de 1971 y Ley 1123 de 2007: vigencia y artículos aplicables.
- Reformas laborales recientes: vigencia y régimen de transición.

## 4. Riesgos conocidos de la adaptación

- Dispositivos citados de memoria: alto riesgo de número equivocado. Por la regla 3 del protocolo, si un número no se confirma, la skill debe usar el instituto por extenso.
- La jerarquía de precedentes en Colombia no es idéntica a la brasileña: la doctrina probable de la Corte Suprema tiene fuerza persuasiva reforzada, no vinculante estricta. Revisar la clasificación de la capa 1 con un abogado colombiano.
- Responsabilidad: la skill se presenta como insumo de trabajo; el abogado responsable firma y responde.

## 5. Pendientes para el usuario

1. Decidir el nombre público de la versión adaptada y si conserva la atribución al autor original en la cabecera (obligatorio por licencia).
2. Completar el campo "adaptado-por" del frontmatter.
3. Verificar los dispositivos de la sección 3 contra fuentes oficiales y reemplazar los marcados como pendientes.
4. Decidir si se publica en el repositorio (rama de trabajo) o se instala localmente. No se hizo commit ni push.
5. Las skills complementarias de la misma familia (antialucinacion-juridica, inferencia-jurisprudencial-mij, critica-adversarial-juridica, validacion-logica-forense, verificar-lendo-a-fonte, revision-que-sugiere, ritual-de-encerramento, handoff-de-sesion) están enlazadas en el README pero no se extrajeron en esta sesión.
