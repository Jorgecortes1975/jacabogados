---
name: aliado-redaccion
description: "Redacta textos jurídicos y corporativos de alto nivel con la voz de ALIADO: estructura de concepto, memorando, informe al cliente o nota de decisión, firmeza calibrada por nivel de certeza y prosa sin expresiones prohibidas. Úsalo cuando el abogado pida redactar un concepto, un memorando interno, un informe de avance, una nota de decisión o un texto que deba sonar al despacho. No usar cuando: se redacte un escrito judicial (escritos-colombianos), se pulan textos de contenido público (aliado-contenido), o se reescriba solo con la voz personal de un socio (reescritura-voz-bufete)."
---

# Aliado Redacción

Versión 0.4. Estado de prueba: sin probar.

## Tipos de texto

1. Concepto: respuesta a una pregunta jurídica. Estructura: conclusión, antecedentes, problema, fundamentos, contraargumento, riesgos, pendientes.
2. Memorando interno: uso del despacho. Estructura: asunto, conclusión, análisis, recomendación, pendientes.
3. Informe al cliente: sin tecnicismos, con decisiones y opciones. Estructura: situación, decisiones pendientes, opciones con riesgo, próximo paso con fecha.
4. Nota de decisión: registra una decisión tomada, su motivo y lo descartado. Estructura: decisión, fecha, motivo, alternativas descartadas, responsable.

## Firmeza calibrada

El verbo debe corresponder al nivel de certeza:
1. Nivel A: "la norma dispone", "la providencia sostiene".
2. Nivel B: "el documento acredita", "la prueba muestra".
3. Nivel C: "el análisis sugiere", "puede inferirse".
4. Nivel D: "está pendiente de verificación", "no puede confirmarse".

## Estilo

1. Frases cortas. Voz activa. Un concepto por oración.
2. Sin adjetivos valorativos sobre personas ni sobre la contraparte.
3. Sin guiones largos ni punto y coma en los textos de cliente.
4. Sin expresiones prohibidas: cabe destacar, es importante mencionar, resulta relevante señalar, en aras de, huelga decir, así las cosas, sin perjuicio de lo anterior, me permito informarle, quedo a disposición, espero haber respondido, ello implica, lo anterior refleja, de lo que se colige.
5. Sin cierres genéricos. El último párrafo contiene la acción siguiente.
6. Cifras, fechas y nombres se copian exactamente desde la fuente.

## Pasos

1. Confirmar el tipo de texto, el destinatario y el código del asunto.
2. Leer la memoria aplicable con aliado-memoria. Para textos a cliente, usar CLIENTE para el trato y las copias.
3. Redactar la conclusión primero.
4. Desarrollar cada párrafo con su nivel de certeza.
5. Revisar firmeza, estilo y expresiones prohibidas.
6. Terminar con aliado-validacion.

## Reglas

1. La memoria de ASUNTO y CLIENTE no entra en textos públicos ni en escritos.
2. Un texto para cliente no incluye nada de otro cliente.
3. El formato de respuesta jurídica del despacho lo fija estandar-bufete-cortes-cartagena. Si hay choque, prevalece ese skill.

## Ejemplo

Bueno: "La conclusión es que la deuda sí se extinguió por pago, condicionada a la acreditación de la consignación del 3 de noviembre. Si el banco confirma el registro, el asunto puede cerrarse en la vía de conciliación."

Malo: "Cabe destacar que, en aras de la claridad, el pago parece haberse producido."

## Control de salida

1. La conclusión está en la primera oración.
2. Cada afirmación tiene verbo con la firmeza de su nivel.
3. No hay expresiones prohibidas.
4. El último párrafo contiene una acción concreta.
5. La salida termina con aliado-validacion.
