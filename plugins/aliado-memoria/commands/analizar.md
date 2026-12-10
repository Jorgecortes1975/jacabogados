---
name: aliado-analizar
description: Analiza un asunto con IRAC, CREAC o CRAC, lee la memoria del asunto y cierra con validación.
arguments:
- name: codigo
  description: "Código del cliente y del asunto, por ejemplo CLI-014 y ASU-031"
  required: true
---

# Analizar asunto

1. Lee la memoria del asunto con aliado-memoria, usando el código del argumento.
2. Aplica aliado-analisis sobre el asunto indicado.
3. Si la conclusión depende de una norma o de una providencia, consulta aliado-investigacion y marca el nivel de cada fuente.
4. Cierra con aliado-validacion y entrega el estado al inicio.

No mezcles información de otros asuntos.
