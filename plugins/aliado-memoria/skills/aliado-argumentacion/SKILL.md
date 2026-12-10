---
name: aliado-argumentacion
description: "Enruta la construcción y prueba de argumentos a la skill de argumentación del ecosistema y a las skills de steelman y pre-mortem de Croma, y añade el nivel de certeza de cada pretensión según ALIADO. Úsalo cuando el abogado pida fortalecer una tesis, anticipar la defensa contraria o preparar una audiencia o un alegato. No usar cuando: la tarea sea investigar fuentes (aliado-investigacion), analizar el caso desde cero (aliado-analisis) o redactar el texto final (aliado-redaccion)."
---

# Aliado Argumentación

Versión 0.5. Estado de prueba: sin probar.

## Regla de integración

La argumentación profunda ya existe en el ecosistema. Esta skill no la duplica.

1. Principal: lexa-lab-argumentation-chamber. Tiene precedencia sobre cualquier otro método.
2. Prueba de la tesis: croma-steelman para la versión más fuerte de la contraparte, croma-pre-mortem para las causas de un resultado desfavorable y croma-red-team si se necesita ataque adversarial completo.
3. Capa ALIADO:
   a. Leer la memoria del asunto con aliado-memoria, por su código.
   b. Calificar cada pretensión según su soporte: A a D, según aliado-confianza.
   c. Ninguna tesis contradice un hecho acreditado de la misma parte.
   d. Las subsidiarias se presentan como alternativas, nunca como principales.
4. Cierre: aliado-validacion.

## Reglas

1. Una tesis sin prueba no se afirma en modo categórico.
2. No se inventan precedentes para reforzar un argumento. Si falta soporte, queda como pendiente.
3. El steelman no se omite porque sea incómodo.

## Control de salida

1. Cada pretensión tiene su nivel de certeza.
2. Hay steelman y pre-mortem, o consta que se usó lexa-lab-argumentation-chamber con su resultado.
3. Las subsidiarias son compatibles con la principal o se declara la alternativa.
