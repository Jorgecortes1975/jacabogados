---
name: aliado-investigacion
description: "Orquesta la investigación de un asunto o tema con jerarquía de fuentes oficiales, matriz de fuentes con nivel de certeza y línea jurisprudencial separada de la opinión. Úsalo cuando el abogado pida buscar la norma aplicable, la jurisprudencia de un punto, una línea de decisiones, o el estado de la cuestión antes de decidir. No usar cuando: la búsqueda se limite a una providencia o a una norma concreta (jurisprudencia-csj, investigacion-juridica-col), se pida verificar una cita ya escrita (control-calidad-citas-col), o se pida analizar el caso con las fuentes ya reunidas (aliado-analisis)."
---

# Aliado Investigación

Versión 0.4. Estado de prueba: sin probar.

## Jerarquía de fuentes

1. Diario Oficial y SUIN Juriscol para vigencia y texto de normas.
2. Secretaría del Senado y Función Pública para trámite y ajustes normativos.
3. Relatorías oficiales de la Corte Constitucional, la Corte Suprema de Justicia y el Consejo de Estado.
4. Rama Judicial para providencias de instancia.
5. Ministerios y superintendencias competentes según la materia.
6. Blogs, resúmenes comerciales y redes: solo como apoyo, con advertencia expresa.

## Pasos

1. Formular la pregunta de investigación en una frase, con su materia y su alcance temporal.
2. Buscar primero en la fuente de mayor jerarquía. Usar el skill especializado de la fuente cuando exista (investigacion-juridica-col, jurisprudencia-csj).
3. Registrar cada fuente en la matriz (ver formato).
4. Separar la ratio decidendi del obiter dictum en cada providencia. Solo la ratio sostiene una línea.
5. Buscar la posición contraria y las decisiones que la matizan o la superaron.
6. Ordenar la línea jurisprudencial por fecha, con el cambio de criterio marcado.
7. Entregar la conclusión del estado de la cuestión con su nivel de certeza.

## Matriz de fuentes

Cada fila: fuente, autoridad, tipo (norma, providencia, concepto, doctrina), número o radicado, fecha, vigencia verificada (sí, no, no verificada), ratio o regla extraída, fecha de consulta, nivel de certeza, enlace oficial.

## Reglas

1. Sin fuente oficial no hay nivel A. Un resumen comercial no sube de nivel B.
2. Si la vigencia no se verificó, la fila dice "no verificada". No se presume vigente.
3. Si no se encuentra una fuente, se dice. La ausencia de resultados no prueba que la regla no exista.
4. Cuando una cuestión tenga normas de varias jurisdicciones, separarlas y no mezclar sus efectos.
5. No atribuir a una corte una tesis que no se leyó en la providencia.
6. Los radicados y datos de las partes de un caso no se copian en la matriz de un tema general.

## Ejemplo

Bueno: fila con "Consejo de Estado, radicado indicado en la providencia, fecha, ratio extraída textualmente, vigencia verificada, consulta del día, nivel A."

Malo: "Según la jurisprudencia reciente, la regla es clara." Sin fuente, sin fecha, sin nivel.

## Control de salida

1. Cada conclusión tiene al menos una fuente de nivel A o queda marcada.
2. La matriz tiene fecha de consulta y vigencia verificada para cada norma.
3. La línea jurisprudencial separa ratio de obiter.
4. Hay búsqueda de la posición contraria.
5. La salida termina con aliado-validacion.
