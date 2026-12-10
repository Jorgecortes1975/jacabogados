# CHANGELOG aliado-memoria

Registra fecha, cambio, motivo, aprobación y versión anterior para poder revertir. No contiene datos de clientes.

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
