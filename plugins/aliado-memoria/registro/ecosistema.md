# Registro de integración del ecosistema

Mapa de los skills del ecosistema por función y por la relación con la memoria. Los nombres vienen de la lista de skills disponibles. Nada de este archivo contiene datos de clientes.

Leyenda de la relación con la memoria:
- LEE: consulta DESPACHO, CLIENTE y ASUNTO antes de producir.
- LEE DESPACHO: consulta solo DESPACHO, porque el resultado puede ser público.
- PROPONE: al terminar, propone entradas nuevas a la memoria para aprobación.
- NO: no participa en la memoria.

## Estudio y aprendizaje

| Skill | Función | Relación con la memoria |
|---|---|---|
| aprende | Extrae aprendizajes reutilizables de una conversación | PROPONE (ya exige confirmación) |
| notas-a-resumen | Ordena notas de reunión en resumen | PROPONE decisiones y compromisos |

## Investigación

| Skill | Función | Relación con la memoria |
|---|---|---|
| investigacion-juridica-col | Investigación con trazabilidad de fuentes | LEE; salida con nivel de certeza |
| jurisprudencia-csj | Providencias de la Corte Suprema | LEE; salida con nivel de certeza |
| escritos-colombianos | Escritos y análisis de procesos | LEE |
| notebooklm-lexa | Memoria entre sesiones de cuadernos | NO; no sustituye a esta memoria |
| youtube-search | Búsqueda de videos | NO |

## Análisis

| Skill | Función | Relación con la memoria |
|---|---|---|
| analisis-documental-col | Análisis documental con trazabilidad | LEE; PROPONE hallazgos del asunto |
| analisis-empresarial-col | Diagnóstico empresarial | LEE |
| matriz-estrategica-col | Decisión y riesgos | LEE; PROPONE la decisión tomada |
| estrategia-multiagente-col | Análisis integral multiárea | LEE |
| lexa-lab-argumentation-chamber | Argumentos y refutaciones | LEE |
| normalizador-datos-col | Limpieza de datos | NO |

## Extracción

| Skill | Función | Relación con la memoria |
|---|---|---|
| analisis-documental-col | Fichas de expediente y de resolución | LEE; PROPONE |
| normalizador-datos-col | Estructuración de tablas | NO |
| resumen-conote-notebooklm | Resumen de sesión como fuente | NO |

## Revisión

| Skill | Función | Relación con la memoria |
|---|---|---|
| cotejo-juridico-col | Protocolo de cotejo de texto producido con IA | LEE |
| control-calidad-citas-col | Verificación de citas | LEE |
| auditoria-pre-radicacion-col | Auditoría antes de radicar | LEE |
| control-adversarial-jac-col | Quince puertas de control de borradores | LEE |
| disciplina-afirmacion-prueba-col | Atar cada afirmación a su prueba | LEE |
| playbook-contratos-col | Semáforo de riesgo contractual | LEE |
| anti-hallucination-v3 | Control transversal de alucinaciones | LEE |

## Contenido público

| Skill | Función | Relación con la memoria |
|---|---|---|
| aliado-linkedin-contenido | Publicaciones de LinkedIn | LEE DESPACHO |
| estrategia-contenido | Pilares y calendario editorial | LEE DESPACHO |
| aliado-prompts | Prompts para pensar, decidir y ejecutar | NO |
| reescritura-voz-bufete | Reescritura con voz del despacho | LEE DESPACHO |
| dream100 | Investigación de contenido del nicho | NO |
| humanizar-la-escritura | Pulido de texto | NO |
| video-motion-bufete-col | Guiones y piezas audiovisuales | LEE DESPACHO |
| landing-page-lexa | Páginas web | LEE DESPACHO |

## Gestión y gobierno

| Skill | Función | Relación con la memoria |
|---|---|---|
| estandar-bufete-cortes-cartagena | Formato de respuesta jurídica | LEE DESPACHO |
| gobernanza-ia-despacho-col | Uso de IA en el despacho | LEE DESPACHO |
| triaje-encargos-col | Clasificación de nuevos encargos | LEE DESPACHO; PROPONE el código de asunto |
| plazos-vencimientos-col | Plazos procesales | NO (pertenece a la ficha del gestor) |
| rutinas-vigilancia-despacho-col | Briefing y cierres | NO |

## Inconsistencia detectada

Varios skills del ecosistema nombran al despacho de forma distinta: Bufete Cortés Cartagena y ABOGADOS ASOCIADOS J.A.C. Desde la versión 0.7.1, este plugin usa exclusivamente la identidad institucional ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S. en sus skills, en el manifiesto y en el encabezado de los informes Word. Los skills externos al plugin no se modificaron; cuando se integren, deben adoptar esa misma denominación.
