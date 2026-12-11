---
name: aliado-investigar
description: Investiga una cuestión jurídica con jerarquía de fuentes oficiales y matriz de fuentes con niveles de certeza.
arguments:
- name: pregunta
  description: "Pregunta de investigación en una frase, con su materia"
  required: true
---

# Investigar cuestión

1. Formula la pregunta del argumento en una frase, con materia y alcance temporal.
2. Aplica aliado-investigacion: jerarquía de fuentes, matriz de fuentes, ratio separada de obiter, búsqueda de la posición contraria.
3. Si el tema es de un asunto concreto, lee su memoria con aliado-memoria, sin copiar datos del cliente a la matriz.
4. Cierra con aliado-validacion.

Lo no verificado queda como nivel D. No se presume vigencia.
