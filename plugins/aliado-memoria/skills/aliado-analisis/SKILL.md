---
name: aliado-analisis
description: "Analiza un asunto con método IRAC, CREAC o CRAC según su naturaleza: detecta cuestiones jurídicas, separa hechos acreditados de informados, construye la regla aplicable, aplica hecho por hecho y produce una matriz de decisión con riesgos. Úsalo cuando el abogado pida analizar un caso, evaluar una situación, decidir entre alternativas o identificar riesgos antes de actuar. No usar cuando: la tarea sea solo buscar fuentes (aliado-investigacion), argumentar una tesis ya fijada (aliado-argumentacion), o validar un texto terminado (aliado-validacion)."
---

# Aliado Análisis

Versión 0.4. Estado de prueba: sin probar.

## Método

Elegir la metodología según la naturaleza de la cuestión:
1. IRAC (Issue, Rule, Application, Conclusion): cuestión concreta con una regla clara.
2. CREAC (Conclusión, Regla, Explicación, Aplicación, Conclusión): cuando el lector necesita la decisión antes del razonamiento.
3. CRAC (Conclusión, Regla, Aplicación, Conclusión): asuntos de trámite y de decisión rápida.

## Pasos

1. Identificar el código del asunto y leer la memoria del asunto con aliado-memoria.
2. Delimitar las cuestiones. Una cuestión por línea, en forma de pregunta.
3. Clasificar los hechos en tres grupos: acreditados (con prueba), informados (sin prueba aún), controvertidos (la contraparte los niega).
4. Para cada cuestión, fijar la regla aplicable. La regla se verifica con aliado-investigacion antes de citarla. Si no está verificada, queda como nivel D.
5. Aplicar hecho por hecho. Cada aplicación indica qué hecho acreditado la sostiene.
6. Construir la matriz de decisión: alternativas, costo, probabilidad cualitativa, plazo, riesgo reputacional y riesgo probatorio.
7. Señalar qué información cambiaría la conclusión. Esa es la lista de pendientes de mayor valor.
8. Entregar la conclusión en una frase, seguida del análisis, y terminar con aliado-validacion.

## Reglas

1. Separar siempre obligación legal, recomendación estratégica y criterio discutible.
2. No estimar probabilidades numéricas sin base documental. Usar niveles: alta, media, baja, con su motivo.
3. Un hecho informado no sostiene una conclusión firme. Si el análisis depende de él, la conclusión queda condicionada.
4. No calcular plazos. Remitir a plazos-vencimientos-col y mostrar solo el método si se pide.
5. El análisis de dos clientes no se mezcla. Cada análisis lleva un solo código.

## Ejemplo

Bueno: "Cuestión 1: ¿procede la excepción de pago? Regla: pendiente de verificación (nivel D). Hecho acreditado: recibo de consignación, fecha verificable (nivel B). Conclusión condicionada a la verificación de la regla."

Malo: "La excepción prospera porque es evidente." Sin regla, sin hecho, sin nivel.

## Control de salida

1. Cada cuestión tiene regla, aplicación y conclusión.
2. Cada hecho indica su grupo.
3. La matriz de decisión tiene al menos dos alternativas.
4. Los pendientes que cambian la conclusión están listados.
5. La salida termina con la validación de aliado-validacion.
