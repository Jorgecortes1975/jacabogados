---
name: aliado-argumentacion
description: "Construye y somete a prueba argumentos jurídicos con el modelo de Toulmin, el steelman de la contraparte, la jerarquía de tesis principal y subsidiarias y el pre-mortem del resultado. Úsalo cuando el abogado pida fortalecer una tesis, anticipar la defensa contraria, preparar una audiencia o un alegato, o decidir qué argumentos llevar. No usar cuando: la tarea sea investigar fuentes (aliado-investigacion), analizar el caso desde cero (aliado-analisis), o redactar el texto final (aliado-redaccion). Para argumentación profunda con teoría de la argumentación, el skill lexa-lab-argumentation-chamber tiene precedencia."
---

# Aliado Argumentación

Versión 0.4. Estado de prueba: sin probar.

## Modelo de Toulmin

Cada argumento se descompone en seis piezas:
1. Pretensión (claim): lo que se afirma.
2. Datos (data): los hechos acreditados que la sostienen.
3. Garantía (warrant): la regla que conecta datos y pretensión.
4. Respaldo (backing): la fuente que legitima la garantía.
5. Calificador (qualifier): el alcance de la afirmación, por ejemplo "en principio" o "salvo prueba en contrario".
6. Refutación (rebuttal): la excepción o la prueba que la debilitaría.

Un argumento sin garantía verificable o sin datos acreditados no pasa a la pieza final.

## Pasos

1. Listar las tesis posibles. Ordenarlas por fortaleza probatoria y jurídica.
2. Elegir una tesis principal y máximo dos subsidiarias. Cada subsidiaria debe ser compatible con la principal o declararse como alternativa.
3. Construir cada argumento en el modelo de Toulmin.
4. Steelman: construir la versión más fuerte de la posición contraria, con la mejor prueba que pueda tener. Responder a esa versión, no a una caricatura.
5. Pre-mortem: suponer que el resultado fue desfavorable. Listar las tres causas más probables.
6. Para cada causa, decidir: reforzar la prueba, cambiar la tesis o aceptar el riesgo con motivo.
7. Entregar la tesis principal, las subsidiarias, el steelman y el pre-mortem. Terminar con aliado-validacion.

## Reglas

1. La calificación de cada pretensión debe corresponder al nivel de su soporte. Una tesis sin prueba no se afirma en modo categórico.
2. Ninguna tesis contradice un hecho acreditado de la misma parte.
3. Las subsidiarias no se presentan como si fueran principales.
4. El steelman no se omite porque sea incómodo. Es la prueba de que la tesis resiste.
5. No se inventan precedentes para reforzar un argumento. Si falta soporte, se marca como pendiente.

## Ejemplo

Bueno: "Pretensión: la obligación se extinguió por pago (calificada: en principio, si la consignación se acredita). Datos: consignación con fecha, nivel B. Garantía: pendiente de verificación (nivel D). Refutación: la contraparte alega imputación a otra obligación."

Malo: "Está claro que pagó y el juez lo reconocerá." Sin datos, sin garantía, sin refutación.

## Control de salida

1. Cada argumento tiene las seis piezas o indica cuál falta.
2. Hay steelman de la contraparte.
3. Hay pre-mortem con tres causas y su decisión.
4. Las subsidiarias son compatibles con la principal o se declara la alternativa.
5. La salida termina con aliado-validacion.
