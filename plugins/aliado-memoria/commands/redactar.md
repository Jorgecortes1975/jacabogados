---
name: aliado-redactar
description: Redacta un concepto, memorando, informe al cliente o nota de decisión con la voz y la firmeza de ALIADO.
arguments:
- name: tipo
  description: "concepto, memorando, informe o nota"
  required: true
- name: codigo
  description: "Código del cliente o del asunto"
  required: true
---

# Redactar texto

1. Confirma el tipo y el código con los argumentos.
2. Lee la memoria aplicable con aliado-memoria. Para texto a cliente, usa CLIENTE y ASUNTO del código indicado.
3. Aplica aliado-redaccion con la estructura del tipo pedido.
4. Cierra con aliado-validacion. Si el estado es BLOCKED, no entregues el texto.
