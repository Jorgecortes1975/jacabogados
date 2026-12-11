---
name: aliado-redaccion
description: "Redacta conceptos, memorandos, informes al cliente y notas de decisión usando la voz y el formato del ecosistema y añade la firmeza calibrada por nivel de certeza de ALIADO. Úsalo cuando el abogado pida un texto que deba sonar al despacho. No usar cuando: se redacte un escrito judicial (escritos-colombianos), se pulan textos de contenido público (aliado-contenido) o se reescriba solo con la voz personal de un socio (reescritura-voz-bufete)."
---

# Aliado Redacción

Versión 0.5. Estado de prueba: sin probar.

## Regla de integración

La voz y el formato del despacho ya están definidos. Esta skill los usa y solo añade la firmeza por nivel.

1. Formato y estilo: estandar-bufete-cortes-cartagena. Si hay choque con otra skill, prevalece esta.
2. Conceptos: redactor-juridico-col. Revisión de estilo final: auditor-redaccion-col.
3. Capa ALIADO:
   a. Leer la memoria aplicable con aliado-memoria. Para textos a cliente, usar CLIENTE y ASUNTO del código indicado.
   b. Ajustar el verbo al nivel: A "la norma dispone", B "el documento acredita", C "el análisis sugiere", D "está pendiente de verificación".
4. Cierre: aliado-validacion.

## Reglas

1. La conclusión va en la primera oración.
2. El último párrafo contiene una acción concreta.
3. La memoria de ASUNTO y CLIENTE no entra en textos públicos ni en escritos.
4. Cifras, fechas y nombres se copian exactamente desde la fuente.

## Control de salida

1. La conclusión está en la primera oración.
2. Cada afirmación tiene verbo acorde a su nivel.
3. Sin expresiones prohibidas del estándar del bufete.
4. Termina con aliado-validacion.
