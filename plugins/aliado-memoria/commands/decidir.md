---
name: aliado-decidir
description: Consolida el expediente de un asunto y genera un memorando de decisión en Word, con conclusión, hechos por nivel, alternativas, pendientes y validación.
arguments:
- name: codigo
  description: "Código del asunto, registrado en la memoria, con el formato ASU-001"
  required: true
- name: pregunta
  description: "Decisión que hay que tomar, en una frase"
  required: true
- name: fuente
  description: "Carpeta de Google Drive, carpeta subida o archivos de la conversación"
  required: true
---

# Decidir sobre un asunto

1. Verifica que el código, la pregunta y la fuente estén completos. Si falta uno, pídelo y detente.
2. Aplica el procedimiento de aliado-expediente: inventario, lectura dirigida, hechos por grupo y nivel, contradicciones, vacíos, alternativas y validación.
3. Escribe la especificación JSON según skills/aliado-expediente/references/esquema-informe.md.
4. Genera el Word con scripts/generar_docx.py. Guárdalo fuera del repositorio, en ~/aliado-salidas/<codigo>/.
5. Entrega la ruta del archivo, el estado PASS, CONDITIONAL o BLOCKED, los tres pendientes más importantes con su responsable, y lo que no pudo verificarse.

No envíes, no radiques, no compartas nada. El informe requiere revisión del abogado responsable.
