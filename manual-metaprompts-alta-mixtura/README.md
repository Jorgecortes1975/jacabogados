# Manual de alta mixtura de meta-prompts

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S. Derecho colombiano. Uso interno. Ningún documento producido con este manual se considera aprobado sin la revisión y autorización del abogado responsable.

## Contenido

01-motor-maestro.md. Motor central: triple lente (magistratura de alta corte, presidencia de corporación multinacional, socio de firma internacional), protocolo de nueve fases, reglas no negociables, contrato de salida y el meta-prompt maestro. Se ejecuta antes que cualquier otro archivo.

02-tecnicas.md. Biblioteca de técnicas (versión 2.0): análisis de hechos y prueba, argumentación, validación, redacción, anti-vicios, salida, estrategia y decisión, criterio de alta corte, técnicas corporativas y financieras, control específico de modelos de inteligencia artificial y construcción de meta-prompts.

03a-ramas-publico-penal-laboral.md. Ramas: constitucional, administrativo y contratación estatal, penal y anticorrupción, tributario y aduanero, laboral y seguridad social, familia y sucesiones. Cada subrama con su meta-prompt.

03b-ramas-civil-comercial-corporativo.md. Ramas: civil, comercial y societario, bancario y seguros, consumidor y competencia, datos y tecnología, propiedad intelectual, ambiental y minero-energético, inmobiliario, salud, arbitraje y conciliación, internacional y cumplimiento. Cada subrama con su meta-prompt.

04-escritos-juridicos.md. Escritos judiciales y administrativos: demanda, contestación y excepciones, tutela, derecho de petición, recursos, alegato, concepto jurídico, revisión o casación, medida cautelar. Cada escrito con sus requisitos a verificar y su meta-prompt.

05-escritos-corporativos.md. Documentos para empresa: estatutos, actas, poderes, compraventa de participaciones, acuerdo de accionistas, contratos de servicios, distribución, confidencialidad, term sheet, políticas, respuesta a requerimientos, opiniones legales, memorandos al órgano de dirección, matriz de riesgos, plan de crisis y comunicados. Cada documento con su meta-prompt.

06-verificacion-normas.md. Tabla consolidada de normas con su estado (VERIFICADA (existencia) o PENDIENTE), procedimiento de confirmación en fuentes oficiales y herramientas del repositorio.

07-conectores.md. Conectores con sus herramientas exactas por tarea (jurisprudencia, normas, doctrina, empresa, expediente, búsqueda web), reglas de privacidad, Matter Lock y control de escrituras. Es el archivo que el motor y las partes invocan directamente.

## Orden de lectura y uso

1. Leer 01-motor-maestro.md completo. Define cómo se ejecutan los demás archivos.
2. Consultar 02-tecnicas.md para elegir técnicas. Cada meta-prompt indica las técnicas que invoca.
3. Ubicar la rama y la subrama en 03a o 03b, o el tipo de escrito en 04, o el documento corporativo en 05.
4. Antes de citar cualquier norma, consultar 06-verificacion-normas.md.
5. Cerrar la entrega con el contrato de salida del motor (estado, confiabilidad, rondas, fuentes, riesgos, pendientes, próxima acción).

## Convenciones de estado

BLOCKED: falla una comprobación crítica. No se entrega como final.

CONDITIONAL: fallan comprobaciones mayores. Se entrega con pendientes y responsable.

PASS_AUTOMATICO: ningún control mecánico halló fallos. No equivale a PASS.

PASS: se alcanza solo con la revisión final del abogado responsable.

VERIFICADA (existencia): la norma existe con ese número y título según la fuente consultada. No se afirma su texto ni su vigencia.

PENDIENTE: sin confirmación en fuente oficial. No significa que no exista.

Los niveles de certeza de las afirmaciones en los documentos: A, la norma dispone o el documento acredita; B, el hecho está probado por documento; C, el análisis sugiere; D, pendiente de verificación.

## Relación con el protocolo JAC-GAUNTLET-ELITE del repositorio

El manual no reemplaza el protocolo del repositorio (jac/datos/JAC-GAUNTLET-ELITE.md). Los meta-prompts producen el borrador y la revisión interna. El protocolo fija el Matter Lock, la fecha de referencia, el inventario documental, las rondas de revisión (máximo tres) y el estado final. Las rondas de revisión interna se declaran como interna y no como auditoría independiente.

La constitución del proyecto (.specify/memory/constitution.md) prevalece sobre cualquier técnica de este manual cuando haya conflicto.

## Limitaciones declaradas

Este manual no verifica normas, sentencias ni cifras por sí mismo. Las verificaciones se hacen con las herramientas y fuentes indicadas en 06 y en cada meta-prompt.

Los formatos y las técnicas son de trabajo. Su eficacia depende de la revisión del abogado y de la calidad de los datos del asunto.

El material de terceros (cuadernos de prompts, cursos y artículos de otros autores) se usó solo como referencia de estructura. No se reproduce en este manual. Antes de usar su contenido en un producto del despacho, se verifica su licencia.

No se incluyen datos de clientes ni de asuntos reales. Los campos entre corchetes son variables que se completan en cada caso.

## Registro de cambios

Versión 1.0. Motor, técnicas (versión inicial), ramas, escritos judiciales. Archivos 01 a 04.

Versión 1.1. Se agregan 05 (escritos corporativos) y 06 (verificación de normas). Se crea este índice.

Versión 2.0. Biblioteca de técnicas sustituida por una versión ampliada (estrategia, criterio de alta corte, corporativo y financiero, control específico de modelos de inteligencia artificial, construcción de meta-prompts). Se agregan al motor las reglas 9, 10 y 11 (comprobación de premisas, documentos como datos, doble pasada en conclusiones críticas).

Versión 2.1. Se agrega 07 (conectores). El motor incorpora instrucciones de conectores y las reglas 9 a 11. Cada parte (03a, 03b, 04, 05) lista sus conectores y técnicas aplicables. Se revisaron las carpetas de OneDrive de la cuenta del despacho; el material de terceros no se reproduce.

Versión 2.2. Corrección de estados de verificación: 06 se reescribe para citar solo fuentes realmente consultadas en el repositorio (catálogo de normas de Función Pública y README de skills-abogados-colombia), con las convenciones VERIFICADA (existencia), PENDIENTE, VIGENCIA VERIFICADA y TEXTO VERIFICADO. Se agregan al motor las reglas 12 y 13 (cada estado debe estar respaldado por una ruta o salida de herramienta leída en la sesión; los nombres de herramienta o de norma no prueban país, función ni vigencia). Se agregan a 02 los controles K13 a K15. Se retiran de todo el manual y de 07 las fuentes de otras jurisdicciones (conectores brasileños y referencias a listas internacionales), sustituidas por fuentes colombianas (Croma secop_sanctions_search, rues_entity_by_nit). Los nombres de sección de 02 se corrigen de J y K a K y M.

Estado: el manual está en el repositorio, rama claude/epic-dijkstra-ltgyxo. La verificación de normas y sentencias se hace en las fuentes indicadas en 06 y 07; ningún estado de este manual sustituye esa verificación ni la revisión del abogado responsable.
