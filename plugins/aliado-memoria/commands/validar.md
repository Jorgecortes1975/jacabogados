---
name: aliado-validar
description: Valida un texto o salida del plugin con la compuerta PASS, CONDITIONAL o BLOCKED.
arguments:
- name: texto
  description: "Ruta del archivo o texto a validar"
  required: true
---

# Validar salida

1. Recibe el texto indicado en el argumento.
2. Aplica aliado-validacion completa: comprobaciones críticas, mayores y menores.
3. Entrega el estado al inicio, las comprobaciones fallidas con su acción y los pendientes con su responsable.

No reemplaza la revisión del abogado responsable.
