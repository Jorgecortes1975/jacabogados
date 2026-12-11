---
name: aliado-argumentar
description: Construye y somete a prueba la tesis de un asunto con Toulmin, steelman y pre-mortem.
arguments:
- name: codigo
  description: "Código del asunto, registrado en la memoria, con el formato ASU-001"
  required: true
---

# Argumentar asunto

1. Lee la memoria del asunto con aliado-memoria, usando el código del argumento.
2. Aplica aliado-argumentacion: tesis principal y subsidiarias, modelo de Toulmin, steelman de la contraparte y pre-mortem con tres causas.
3. Para argumentación profunda con teoría de la argumentación, usa lexa-lab-argumentation-chamber.
4. Cierra con aliado-validacion.
