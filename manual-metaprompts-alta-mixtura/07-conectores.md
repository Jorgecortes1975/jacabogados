# 07. Conectores: uso directo en las instrucciones

Este archivo indica qué conector usar para cada tarea del manual, con el nombre exacto de la herramienta. Los conectores son fuentes de descubrimiento y de datos. Lo que devuelven se trata como dato a verificar, no como verdad jurídica. Ninguna conclusión se cita al conector: se cita la fuente oficial que el conector permite localizar.

## 1. Reglas generales de uso

Regla 1. Carga antes de usar. Las herramientas de conectores pueden estar diferidas. Antes de llamar a una herramienta, cárgala con ToolSearch usando "select:" y el nombre exacto. Ejemplo: select:mcp__Croma__corte_constitucional_rulings_search.

Regla 2. Fuente oficial primero. El conector localiza. La cita se hace a la providencia, norma o documento oficial, con su enlace y fecha de consulta. Nunca se cita el resumen, la ficha o el título que genera el conector (técnica C6 de 02-tecnicas.md).

Regla 3. Estado por resultado. Si el conector responde con el documento, se registra la fuente y la fecha. Si responde "no encontrado", se registra como "no encontrado en la fuente consultada", nunca como "no existe". Si falla, la afirmación queda PENDIENTE y el fallo se anota en las verificaciones pendientes.

Regla 4. Privacidad en consultas externas. Las consultas a buscadores o a bases externas (web_search, firecrawl_search, firecrawl_scrape, Legal_Data_Hunter, Croma web_search) usan solo términos genéricos, número de norma, número de providencia o radicado. Nunca se envían nombres de clientes, cédulas, NIT de clientes, direcciones ni hechos identificables. Así lo exige la política de tratamiento de información del ecosistema.

Regla 5. Matter Lock en cada consulta. Cada búsqueda y cada lectura se etiqueta con el asunto activo. Si un resultado pertenece a otro asunto, se excluye y se registra (técnica A4). Un resultado de otra cuenta o de otro asunto nunca entra en el producto.

Regla 6. Lectura o búsqueda, no escritura. Por defecto los conectores se usan solo para leer y buscar. Crear, modificar, enviar, programar, subir o eliminar requiere instrucción expresa del abogado para esa acción concreta, y el destino se confirma antes de ejecutar. Los conectores de escritura incluyen, entre otros: Olivialegal notas_crear, notas_editar, tareas_crear, agenda_crear; Custodio_Legal create de borradores; Microsoft_365 outlook_send_mail, outlook_create_draft, sharepoint_upload_file; Gmail send_message y create_draft; Croma create_monitor, update_monitor, delete_monitor; Google_Drive create_file, update_file, share_file.

Regla 7. Cálculo de plazos. Los cálculos de términos se hacen con las herramientas de calendario judicial, pero el resultado es informativo. Custodio_Legal compute_deadline y Olivialegal calendario_judicial_contar_dias_habiles no reemplazan la verificación del abogado sobre fecha inicial, notificación y norma aplicable (técnica A6). Si la fecha inicial no consta, se pregunta antes de calcular.

Regla 9. Verificar el país de cada herramienta. Croma cubre varios países. Antes de usar una herramienta en un asunto colombiano, leer su descripción cargada con ToolSearch y comprobar el campo "Country". Ejemplo ya verificado: mcp__Croma__pgfn_debts_search y mcp__Croma__mte_employer son de Brasil y no se usan en asuntos colombianos. Un nombre de herramienta no basta para saber su país o su función.

Regla 8. Discrepancia entre conectores. Si dos conectores dan resultados distintos sobre la misma norma o providencia, se declara la discrepancia, se verifica en la fuente oficial y se registra cuál prevalece (técnica C6, nivel de existencia).

## 2. Conectores por tipo de tarea

### 2.1 Jurisprudencia colombiana

Corte Constitucional. mcp__Croma__corte_constitucional_rulings_search para buscar; mcp__Croma__corte_constitucional_ruling para leer la providencia con su ficha. Para sentencias de unificación y líneas de precedente, usar también H2 de 02-tecnicas.md.

Consejo de Estado. mcp__Croma__consejo_estado_rulings_search y mcp__Croma__consejo_estado_ruling.

Corte Suprema de Justicia. mcp__Croma__corte_suprema_rulings_search y mcp__Croma__corte_suprema_ruling.

Jurisdicción ordinaria. mcp__Croma__pjud_civil_court_rulings_search, mcp__Croma__pjud_labor_court_rulings_search, mcp__Croma__pjud_criminal_court_rulings_search, mcp__Croma__pjud_family_court_rulings_search, mcp__Croma__pjud_supreme_court_rulings_search.

Jurisdicción administrativa y de procesos. mcp__Croma__samai_rulings_search para providencias y procesos de la jurisdicción de lo contencioso administrativo.

Relatorías de la Superintendencia de Industria y Comercio. mcp__Croma__sic_relatoria_rulings_search y mcp__Croma__sic_sentencias_rulings_search para consumo, competencia y datos.

Relatorías y conceptos de Supersociedades. mcp__Croma__supersociedades_relatoria_documents_search y mcp__Croma__supersociedades_relatoria_historical_rulings_search.

Actuaciones de un proceso. mcp__Croma__rama_judicial_cases_by_radicado (por radicado, con cuidado de no enviar datos de partes), mcp__Croma__rama_judicial_audiencias_hearings. Para el expediente propio del despacho, preferir mcp__Custodio_Legal__get_matter y mcp__Custodio_Legal__list_recent_court_actions.

Biblioteca jurídica del despacho en Olivia. mcp__Olivialegal__derecho_buscar para buscar normas y sentencias, mcp__Olivialegal__derecho_leer para leer el texto con su enlace, mcp__Olivialegal__derecho_citada_por para ver quién la cita (útil para la línea jurisprudencial), mcp__Olivialegal__derecho_recientes para novedades. Al citar, usar el enlace que Olivia devuelve y, si existe, el enlace oficial.

Fichas de Atlas (filtro de entrada). mcp__Atlas_Name_Abogados__atlas_buscar para localizar documentos de derecho público y contratación estatal; mcp__Atlas_Name_Abogados__atlas_obtener para leer la ficha; después se abre el documento oficial del enlace "documento_oficial" y se lee ahí. La ficha no se cita. mcp__Atlas_Name_Abogados__firma_paginas solo para identificar a la firma que publica la ficha.

### 2.2 Normas y vigencia

Catálogo de normas. mcp__Croma__funcion_publica_norms_search para buscar y mcp__Croma__funcion_publica_norm para leer. Indica existencia y texto publicado; la vigencia se confirma en el registro oficial (técnica C6). Para la confirmación de existencia también existe el comando del repositorio python3 -m normas_col consultar, descrito en 06-verificacion-normas.md.

Normas del Congreso y comparadas. mcp__Legal_Data_Hunter__search con namespace legislation para comparación con otras jurisdicciones; mcp__Legal_Data_Hunter__resolve_reference para resolver una cita a su documento exacto; mcp__Legal_Data_Hunter__get_document para el texto. Solo para comparación: no sustituye la fuente colombiana.

Plazos y calendario. mcp__Custodio_Legal__get_deadline_rules lista los términos con su norma; mcp__Custodio_Legal__count_business_days y mcp__Custodio_Legal__compute_deadline calculan con calendario judicial; mcp__Olivialegal__calendario_judicial_es_dia_habil y mcp__Olivialegal__calendario_judicial_sumar_dias_habiles para verificar días hábiles. Ver regla 7.

### 2.3 Doctrina, conceptos y regulación administrativa

DIAN. mcp__Croma__dian_doctrina_search y mcp__Croma__dian_doctrina_document para conceptos y doctrina tributaria. Para tributario y aduanero (03a sección 4).

Superintendencia Financiera. mcp__Croma__superfinanciera_doctrine_search y mcp__Croma__superfinanciera_regulations_search (03b sección 9).

Supersociedades. mcp__Croma__supersociedades_companies_search, mcp__Croma__supersociedades_company, mcp__Croma__supersociedades_financial_statements, mcp__Croma__supersociedades_shareholders, mcp__Croma__supersociedades_insolvency_processes_search (03b secciones 8 y 16; 05 documentos de respuesta a requerimientos).

Propiedad industrial. mcp__Croma__sic_ip_trademarks_search y mcp__Croma__sic_ip_patents_search para marcas y patentes (03b sección 12).

Gacetas y publicación oficial. mcp__Croma__imprenta_gacetas_search y mcp__Croma__gov_pages_search para localizar publicaciones oficiales. El Diario Oficial se consulta en su sitio oficial mediante mcp__Firecrawl__firecrawl_scrape cuando la URL es conocida.

### 2.4 Empresa, contratación y contraparte

Registro empresarial. mcp__Croma__rues_entity_by_nit y mcp__Croma__rues_entities_by_name para verificar existencia y datos de una sociedad. Enviar solo el NIT de la sociedad, nunca datos de personas naturales.

Contratación estatal. mcp__Croma__secop_processes_search, mcp__Croma__secop_contracts_search y mcp__Croma__secop_sanctions_search (03a sección 2 y 05 sección 11).

Cumplimiento y listas restrictivas. mcp__Croma__ofac_sanctions_screen para cribado de contrapartes y mcp__Croma__ofac_sanctions_search para búsquedas (03b sección 17, SAGRILAFT y debida diligencia). El resultado de cribado es un aviso que requiere verificación, no una conclusión.

Arbitraje. mcp__Croma__ccb_arbitration_awards_search para laudos de la Cámara de Comercio de Bogotá (03b sección 16).

Seguridad social. mcp__Croma__ruaf_affiliations para afiliaciones (03a sección 5).

Inmobiliario y catastro. mcp__Croma__igac_property para predios por número predial (03b sección 14). Solo con el número predial del encargo.

Salud. mcp__Croma__invima_registrations_search para registros sanitarios (03b sección 15).

### 2.5 Documentos del asunto y expediente

Documentos en la nube del despacho. mcp__Microsoft_365__sharepoint_search para buscar por contenido o nombre, y mcp__Microsoft_365__read_resource para leer el archivo completo con su URI file:///. Para archivos de más de una página, leer por páginas con startPage hasta el final.

Documentos en Google Drive. mcp__Google_Drive__search_files para localizar y mcp__Google_Drive__read_file_content para leer. Los PDF de más de 80 páginas exigen descarga completa (mcp__Google_Drive__download_file_content) antes de afirmar que un dato no está en el documento.

Expediente en Custodio. mcp__Custodio_Legal__search_matters para localizar un asunto por radicado o palabras; mcp__Custodio_Legal__get_matter para la ficha; mcp__Custodio_Legal__get_timeline para la cronología de actuaciones (técnica A1); mcp__Custodio_Legal__list_matter_notes para la bitácora; mcp__Custodio_Legal__get_attention_items para lo pendiente de decisión; mcp__Custodio_Legal__search_matter_knowledge para buscar dentro del conocimiento del asunto; mcp__Custodio_Legal__get_source_text para leer el texto extraído de una fuente, por páginas.

Expediente en Olivia. mcp__Olivialegal__procesos_ficha para la ficha, mcp__Olivialegal__procesos_actuaciones para actuaciones, mcp__Olivialegal__documentos_leer para documentos, mcp__Olivialegal__notas_leer para notas. Los datos del proceso son del despacho; se citan como "en Olivia" o "en Custodio", sin nombrar la herramienta.

Agenda y vigilancia. mcp__Custodio_Legal__get_my_day y mcp__Custodio_Legal__get_agenda para lo que vence; mcp__Custodio_Legal__list_publication_alerts para alertas de publicaciones; mcp__Olivialegal__agenda_listar para la agenda de Olivia.

Correo. mcp__Microsoft_365__outlook_email_search y mcp__Gmail__search_threads solo para leer lo que el abogado indique, con el asunto identificado. No se envían correos sin instrucción expresa (regla 6).

### 2.6 Búsqueda web y fuentes abiertas

Búsqueda general. mcp__Croma__web_search o mcp__Firecrawl__firecrawl_search con términos genéricos (regla 4). Los resultados de búsqueda no son fuente: se abre la fuente oficial.

Lectura de una página oficial. mcp__Firecrawl__firecrawl_scrape con url y objective, cuando la URL es oficial y conocida.

Doctrina académica. mcp__Firecrawl__firecrawl_research_search_papers para literatura científica o académica, con su DOI como cita.

Búsqueda gubernamental de Estados Unidos. mcp__Firecrawl__firecrawl_gov_search solo para comparación con normas estadounidenses. No aplica al derecho colombiano.

### 2.7 Directorios de empresa y datos de terceros

Radicado Uno. mcp__Radicado_Uno__radicadouno_buscar_empresa y mcp__Radicado_Uno__radicadouno_comprobar_empresa. Antes de usarlos, leer la descripción de la herramienta con ToolSearch, porque su alcance debe confirmarse en cada caso. Los resultados se verifican en el registro oficial (mcp__Croma__rues_entity_by_nit) antes de usarse.

### 2.8 Fuera de alcance

CENDOJ_Apify cubre jurisprudencia española; no se usa para derecho colombiano salvo para comparación declarada. El conector de Apify en general exige pagos por actor y no se usa sin autorización del abogado.

Otros conectores del entorno (Slack, Calendar, Docs, Sheets, Canva, ElevenLabs, Higgsfield, Apollo, Windsor, Adobe, Figma y similares) no tienen función en este manual. Su uso solo se justifica si el abogado lo pide para una tarea concreta fuera de la producción jurídica.

## 3. Procedimiento de búsqueda por encargo

Paso 1. Declarar el asunto activo (Matter Lock) y la fecha de referencia.

Paso 2. Elegir los conectores del punto 2 según la rama del manual, cargándolos con ToolSearch.

Paso 3. Buscar con términos genéricos. Registrar en el inventario cada consulta, el conector, la fecha y el número de resultados.

Paso 4. Leer las fuentes oficiales de los resultados que se usarán. Registrar enlace y fecha de consulta.

Paso 5. Clasificar cada cita con su nivel (técnica C6): existencia, vigencia y uso. Lo no confirmado queda PENDIENTE.

Paso 6. Llevar al bloque de salida (motor, sección 5) las consultas que fallaron, los conectores no disponibles y las discrepancias.

## 4. Estado de este archivo

Este archivo describe los nombres de herramienta tal como aparecen en el entorno del despacho en la fecha de su redacción. Si un conector cambia de nombre o deja de estar disponible, la herramienta se marca como no disponible y se consulta por otra vía indicada en este archivo. El uso de cada conector debe verificarse antes de cada encargo, porque las herramientas pueden variar.

Ninguna consulta a conectores se realizó durante la redacción de este archivo para verificar normas. Este archivo es una guía de uso, no una verificación.
