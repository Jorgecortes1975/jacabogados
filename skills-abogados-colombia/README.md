# Skills jurídicos para abogados colombianos (versión adaptada)

Adaptación de los skills del repositorio público AI Skills para Abogados Colombianos (cadavidalvarado/legal-ai-skills-colombia), licenciados bajo MIT. Copyright (c) 2026 AI Skills para Abogados Colombianos. La licencia MIT original se conserva en el repositorio de origen.

Qué cambió respecto del original:

1. Cada cita normativa tiene una marca de verificación: VERIFICADA o PENDIENTE DE VERIFICACIÓN. El original citaba normas y sentencias sin verificarlas.
2. Se eliminó la jurisprudencia que no pudo verificarse, incluidos números de sentencia citados como hitos.
3. Se eliminaron emojis, viñetas con guion y asteriscos, y se usa prosa formal y numeración.
4. Se incorporó la frase de advertencia cuando no se puede confirmar una fuente.
5. Se conservó la estructura de cada skill, porque es útil y está bien pensada.

Estado de verificación de las normas citadas, a 2 de noviembre de 2026, según el catálogo oficial local de normas (Función Pública):

VERIFICADAS (existencia): Ley 1755 de 2015, Ley 1564 de 2012, Ley 1437 de 2011, Ley 906 de 2004, Ley 599 de 2000, Decreto 2591 de 1991, Ley 1480 de 2011, Ley 1581 de 2012.

PENDIENTES (no figuran en el catálogo local o no confirmadas en fuente oficial): Código Civil, Código de Comercio, Código Procesal del Trabajo, Ley 712 de 2001, Ley 472 de 1998, Ley 1123 de 2007, Ley 2502 de 2025 y Ley 2213 de 2022. La Ley 2502 de 2025 es la más sensible: el original la presentaba como vigente con sanciones desde julio de 2026, y no pude confirmarlo.

Sentencias: ninguna de las citadas en el original quedó verificada. Ver el skill investigacion-juridica para la regla de tratamiento.

Recursos no verificados del original: el archivo recursos/fuentes-oficiales.md afirma que sus enlaces se verificaron en junio de 2026. No los comprobé uno por uno y no los incluyo como fuente sin confirmación.

Uso: cada skill se pega como primer mensaje de la conversación o como instrucciones de un proyecto. Antes de usar cualquier resultado, verifique las normas en SUIN Juriscol y las sentencias en la relatoría oficial.

Responsabilidad: los skills producen borradores de apoyo. La opinión y la firma son del abogado.

## Skills incorporados desde el paquete «Skills» (diciembre de 2026)

Se incorporaron cinco skills del paquete entregado por el abogado (Skill_Ojeador_CorteSuprema, Skill_Consejo_de_Estado, Skill_Corte_Constitucional, Skill_Busqueda_Biblioteca_RamaJudicial y Skill_manual-de-marca-abogado). Se copiaron sin cambios de contenido jurídico. La guía PDF de instalación no se incorporó porque describe el procedimiento de carga en claude.ai, no el contenido de la skill.

Cambios aplicados:

1. Se añadió el campo `license` en el encabezado de cada SKILL.md. El paquete de origen no trae archivo LICENSE, así que la licencia queda pendiente de confirmar. No se asume ninguna.
2. Se conservaron los anexos y scripts tal como vinieron. Los anexos de cotejo contienen código dentro de archivos Markdown: no se ejecuta por sí solo.
3. No se modificó ninguna cita, número de sentencia ni dato normativo. Las afirmaciones de vigencia y los radicados de esas skills no están verificados por esta carpeta.

Pendientes antes de usar estas skills:

1. Confirmar la licencia con el autor antes de publicar el repositorio.
2. La versión de jurisprudencia-csj de este paquete es una versión de Ojeador sin Croma. No es la versión adaptada a ALIADO que está instalada en el entorno de trabajo del despacho. Si se usan ambas, hay que decidir cuál rige.
3. Dependencias externas no incluidas: los conectores Croma y Firecrawl, el sitio ojeador.cortesuprema.gov.co, el SIDN de la Rama Judicial y la relatoría de la Corte Constitucional y del Consejo de Estado. No se verificó que estén disponibles.
4. manual-de-marca-abogado requiere `npm install docx` y `pip install "rembg[cpu]" pillow`. La primera ejecución de quitar_fondo.py descarga un modelo de unos 170 MB desde internet.
5. Los scripts de manual-de-marca-abogado no se ejecutaron en esta incorporación.

Verificación: estas skills son herramientas de apoyo. Toda cita de sentencia o norma debe cotejarse contra la fuente oficial antes de usarla en un escrito, y la firma es del abogado responsable.
