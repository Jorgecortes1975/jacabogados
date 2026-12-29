# CHANGELOG aliado-memoria

Registra fecha, cambio, motivo, aprobación y versión anterior para poder revertir. No contiene datos de clientes.

## 0.8.0: 2026-12-29
- Cambio: skill nueva aliado-prompts, con instrucción base y diez prompts para pensar, decidir y ejecutar.
- Cambio: aliado-contenido 0.6 incorpora veinte plantillas de gancho en references/ganchos.md y exige que la pieza cumpla lo que el gancho anuncia.
- Motivo: material de redes entregado por el abogado responsable, reescrito y mejorado.
- Versión anterior: 0.7.2.
- Aprobación: actualización solicitada por el abogado responsable; revisión final pendiente.
- Estado de prueba: sin probar.

## 0.7.2: 2026-12-11
- Cambio: scripts/generar_docx.py rechaza un estado PASS sin controles que lo respalden; sin controles solo se admiten CONDITIONAL o BLOCKED.
- Cambio: la validación previa exige fecha_corte en formato AAAA-MM-DD estricto (antes aceptaba 20260101) y responde con un mensaje claro cuando controles no es una lista, un control o un bloque no es un objeto, o un ítem o encabezado no es texto.
- Motivo: observaciones de la revisión del PR 58.
- Pruebas: scripts/test_estado.py pasa de 21 a 29 pruebas, todas en verde.
- Versión anterior: 0.7.1.
- Aprobación: corrección autorizada por el abogado responsable el 11 de diciembre de 2026; revisión final pendiente.
- Estado de prueba: generador probado con datos sintéticos; sin probar con expediente real.

## 0.7.1: 2026-12-10
- Cambio: identidad institucional única, ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S., en el encabezado de los informes Word, el manifiesto del plugin y el README.
- Cambio: scripts/generar_docx.py valida la especificación antes de escribir: formato de fecha_corte, tipos de bloque, campos obligatorios y filas de tabla con tantas celdas como encabezados. Antes, una fila más larga que los encabezados rompía la generación con un error interno.
- Cambio: el estado del informe se calcula desde los controles (incorporado en d204a5a) y queda documentado en references/esquema-informe.md.
- Cambio: los ejemplos de las skills usan códigos sintéticos ASU-000 y CLI-000, y los comandos piden el código registrado en la memoria con el formato ASU-001.
- Pruebas: scripts/test_estado.py pasa de 14 a 21 pruebas, todas en verde.
- Versión anterior: 0.7.0.
- Aprobación: pendiente del abogado responsable.
- Estado de prueba: generador probado con datos sintéticos; sin probar con expediente real.

## 0.2: 2026-12-10
- Cambio: renombrado de memoria-despacho a aliado-memoria. Reescritura completa del cuerpo: propósito, reglas de destino y jerarquía, aislamiento por código, prohibición de datos personales, forma de las entradas, control de salida con cinco criterios.
- Motivo: nombre más corto e identidad ALIADO. Contenido más preciso y verificable.
- Versión anterior: 0.1 (memoria-despacho), creada a partir del artículo "Las memorias de Abocentia" (Toga & Código Nº 132).
- Aprobación: aprobado por el abogado responsable en la sesión del 10 de diciembre de 2026.
- Estado de prueba: sin probar.

## 0.1: 2026-12-10
- Cambio: creación inicial como memoria-despacho.
- Versión anterior: ninguna.
- Aprobación: no registrada en esta versión.
- Estado de prueba: sin probar.

## 0.7: 2026-12-10
- Cambio: nuevo skill aliado-expediente, que consolida un expediente completo: inventario, hechos por grupo y nivel, contradicciones, vacíos, alternativas, validación y memorando de decisión.
- Cambio: nuevo generador scripts/generar_docx.py, que produce un Word con encabezado reservado, estado de validación en el pie y tablas. Probado con ejemplos/ejemplo-sintetico.json.
- Cambio: nuevo comando /aliado-decidir (codigo, pregunta, fuente).
- Cambio: el procedimiento de aliado-expediente funciona sin las skills del ecosistema. Si están, se usan; si no, el informe dice qué no se usó.
- Motivo: la versión 0.6 solo tenía instrucciones y no producía un entregable.
- Versión anterior: 0.6.0.
- Límites: no se probó con un expediente real. Los informes se guardan fuera del repositorio.
- Aprobación: pendiente del abogado responsable.
- Estado de prueba: el generador, sin probar con expediente real. El procedimiento, sin probar.

## 0.6: 2026-12-10
- Cambio: aliado-indice registra las fuentes de expedientes: Google Drive (conector disponible), OneDrive (sin conector en esta sesión) y carpetas subidas por el abogado, una por asunto.
- Motivo: el abogado confirmó dónde viven los expedientes.
- Versión anterior: 0.5.0.
- Aprobación: pendiente del abogado responsable.
- Pendiente: estructura de carpetas por asunto, conector de OneDrive y lista de documentos esperados.
- Estado de prueba: sin probar. No se ha leído ningún expediente real.

## 0.5: 2026-12-10
- Cambio: las seis skills de método (aliado-analisis, aliado-investigacion, aliado-argumentacion, aliado-redaccion, aliado-validacion, aliado-contenido) dejan de tener método propio. Ahora buscan primero la skill existente del ecosistema y solo añaden la capa de ALIADO: memoria, niveles A a D y la compuerta PASS, CONDITIONAL o BLOCKED.
- Motivo: búsqueda previa del ecosistema. Ya existían skills para análisis (subsuncion-juridica-col, concepto-juridico), investigación (investigacion-juridica-col, jurisprudencia-csj), argumentación (lexa-lab-argumentation-chamber, croma-steelman, croma-pre-mortem), redacción (estandar-bufete-cortes-cartagena, redactor-juridico-col), validación (cotejo-juridico-col, control-adversarial-jac-col, auditoria-pre-radicacion-col) y contenido (aliado-linkedin-contenido, estrategia-contenido, dream100). Duplicarlas creaba dos fuentes de verdad.
- Versión anterior: 0.4.0 (método propio, sin integración).
- Aprobación: pendiente del abogado responsable.
- Límite: las skills del ecosistema viven fuera de este repositorio. Sus nombres se tomaron de la lista de skills disponibles en la sesión, no de su cuerpo. Antes de usar cada enlace hay que leer su SKILL.md.
- Estado de prueba: sin probar.

## 0.4: 2026-12-10
- Cambio: se agregan seis skills de método (aliado-analisis, aliado-investigacion, aliado-argumentacion, aliado-redaccion, aliado-validacion, aliado-contenido) y seis comandos (/aliado-analizar, /aliado-investigar, /aliado-argumentar, /aliado-redactar, /aliado-validar, /aliado-generar-contenido).
- Cambio: corrección del frontmatter de todos los skills. Las descripciones tenían dos puntos sin comillas y no eran YAML válido. Ahora van entre comillas. El contenido no cambió.
- Cambio: versión del plugin a 0.4.0 y descripción del marketplace actualizada.
- Motivo: integrar en un solo plugin el método de análisis, investigación, argumentación, redacción, validación y contenido, con compuerta de salida y niveles de certeza.
- Versión anterior: 0.3.0.
- Aprobación: pendiente de aprobación del abogado responsable para el uso en asuntos reales.
- Pendiente: las fuentes de metodología (IRAC, CREAC, CRAC, Toulmin, pre-mortem, steelman) son doctrina general; no están citadas a fuente jurídica colombiana. Las referencias a skills vecinos deben verificarse en el ecosistema antes de usarse.
- Estado de prueba: sin probar.

## 0.3: 2026-12-10
- Cambio: el skill pasa a ser el plugin aliado-memoria, con tres skills: aliado-memoria, aliado-indice y aliado-confianza. Se agregan registro del ecosistema y bloque de contexto para los skills vecinos. Se retira la copia en .claude/skills/.
- Motivo: integrar la memoria con estudio, análisis, investigación, extracción, revisión y contenido, con trazabilidad y niveles de certeza.
- Versión anterior: 0.2 (skill suelto en .claude/skills/aliado-memoria).
- Aprobación: aprobado por el abogado responsable en la sesión del 10 de diciembre de 2026.
- Pendiente: los skills de claude.ai y de plugins sincronizados no están en este repositorio. El bloque de contexto debe pegarse a mano en cada uno.
- Estado de prueba: sin probar.
