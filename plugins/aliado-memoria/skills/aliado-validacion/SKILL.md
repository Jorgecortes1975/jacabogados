---
name: aliado-validacion
description: "Aplica la compuerta de salida PASS, CONDITIONAL o BLOCKED a cualquier producto del plugin usando las skills de control del ecosistema para citas, adversario y pre-radicación. Úsalo al final de cualquier análisis, concepto, argumentación, redacción o contenido, y cuando el abogado pida revisar o certificar un texto antes de usarlo. No usar cuando: se revise un escrito para radicar (auditoria-pre-radicacion-col) o se verifique una cita concreta (control-calidad-citas-col); esas tareas tienen precedencia."
---

# Aliado Validación

Versión 0.5. Estado de prueba: sin probar.

## Regla de integración

Los controles existen en el ecosistema. Esta skill solo aplica la compuerta de estado de ALIADO sobre sus resultados.

1. Citas: cotejo-juridico-col y control-calidad-citas-col.
2. Riesgo de contraparte: control-adversarial-jac-col. Para una revisión independiente, croma-revisar.
3. Escritos para radicar: auditoria-pre-radicacion-col.
4. Capa ALIADO, la compuerta:
   a. PASS: ninguna comprobación crítica falla y las citas tienen nivel.
   b. CONDITIONAL: fallan comprobaciones mayores, con pendientes y responsable.
   c. BLOCKED: falla una comprobación crítica. No se entrega.

## Comprobaciones críticas de ALIADO

1. Ningún dato personal, nombre completo de persona natural, cédula, teléfono ni radicado completo en un texto que pueda salir del despacho.
2. Ninguna norma o sentencia sin nivel, o afirmada como vigente sin fuente oficial.
3. Ninguna mezcla de datos de dos clientes o asuntos.
4. Ninguna entrada procesal en la memoria.
5. Ninguna afirmación categórica sin prueba documental.

## Reglas

1. Ningún estado sustituye la revisión del abogado responsable.
2. Cada comprobación fallida lleva una acción y un responsable.

## Control de salida

1. El estado va al inicio.
2. Las comprobaciones de las skills del ecosistema se citan por nombre.
3. Un BLOCKED no se entrega como final.
