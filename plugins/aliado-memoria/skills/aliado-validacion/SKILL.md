---
name: aliado-validacion
description: "Valida cualquier salida del plugin antes de entregarla, con una compuerta de estado PASS, CONDITIONAL o BLOCKED, comprobando trazabilidad, consistencia interna, soporte probatorio, citas, tratamiento de la contraparte, datos personales y estilo. Úsalo al final de cualquier análisis, concepto, argumentación, redacción o contenido del plugin, y cuando el abogado pida revisar o certificar un texto antes de usarlo. No usar cuando: se requiera revisar un escrito judicial para radicar (auditoria-pre-radicacion-col) o verificar una cita concreta (control-calidad-citas-col); esas tareas tienen precedencia."
---

# Aliado Validación

Versión 0.4. Estado de prueba: sin probar.

## Estados de salida

1. PASS: cumple todas las comprobaciones. Puede entregarse a revisión del abogado.
2. CONDITIONAL: cumple lo esencial, pero tiene pendientes marcados. Puede entregarse solo como borrador con esos pendientes visibles.
3. BLOCKED: incumple una comprobación crítica. No se entrega.

Ningún estado sustituye la revisión del abogado responsable.

## Comprobaciones

Críticas (si fallan, BLOCKED):
1. Ningún dato personal, nombre completo de persona natural, cédula, teléfono o radicado completo en un texto que pueda salir del despacho.
2. Ninguna norma, sentencia o cita sin nivel de certeza, o afirmada como vigente sin fuente oficial.
3. Ninguna mezcla de datos de dos clientes o asuntos.
4. Ninguna entrada procesal en la memoria.
5. Ninguna afirmación categórica sobre un hecho sin prueba documental.

Mayores (si fallan, CONDITIONAL):
6. Cada cifra, fecha y nombre coincide con su fuente.
7. La conclusión aparece en la primera oración.
8. El verbo de cada afirmación corresponde a su nivel de certeza.
9. La contraparte se trató en su versión más fuerte.
10. Los pendientes tienen responsable.

Menores (se corrigen sin cambiar el estado):
11. Expresiones prohibidas, guiones largos, punto y coma en textos de cliente.
12. Cierre con acción concreta, sin frases genéricas.

## Pasos

1. Identificar el tipo de salida y el código del asunto o del contenido.
2. Aplicar las comprobaciones críticas. Si una falla, BLOCKED, y se indica cuál.
3. Aplicar las mayores. Si alguna falla, CONDITIONAL, y se listan los pendientes.
4. Aplicar las menores y corregirlas.
5. Entregar el texto corregido con el estado al inicio y la lista de comprobaciones.

## Formato del informe de validación

Estado: PASS, CONDITIONAL o BLOCKED.
Comprobaciones fallidas: número, descripción, acción para corregir.
Pendientes: cada uno con responsable.
Nivel de certeza global: el más bajo de las conclusiones principales.

## Ejemplo

Bueno: "Estado: CONDITIONAL. Comprobación 6 fallida: la fecha de la consignación no coincide con el soporte. Acción: verificar el soporte antes de enviar. Responsable: abogado del asunto."

Malo: "Revisado, todo bien." Sin comprobaciones, sin estado.

## Control de salida

1. El estado está al inicio.
2. Cada comprobación fallida tiene una acción.
3. Ninguna salida con estado BLOCKED se entrega como final.
