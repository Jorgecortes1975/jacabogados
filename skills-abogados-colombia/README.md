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

Integración al plugin jac-legal-os (diciembre de 2026): analisis-contratos y comunicaciones-clientes pasaron a la carpeta skills/ del plugin. Allí su regla de verificación remite al skill jac-verificar y ya no contiene estados de verificación fijados en una fecha. Cada uno lleva la licencia MIT original en LICENSE.txt. Los skills investigacion-juridica y redaccion-escritos quedan en esta carpeta como referencia, porque sus funciones se cruzan con jac-agente y jac-gauntlet.

Uso: cada skill se pega como primer mensaje de la conversación o como instrucciones de un proyecto. Antes de usar cualquier resultado, verifique las normas en SUIN Juriscol y las sentencias en la relatoría oficial.

Responsabilidad: los skills producen borradores de apoyo. La opinión y la firma son del abogado.
