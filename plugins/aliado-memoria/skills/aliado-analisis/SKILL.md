---
name: aliado-analisis
description: "Enruta el análisis de un asunto a la skill existente del ecosistema y añade la capa de ALIADO: lectura de la memoria del asunto, grupos de hechos y niveles de certeza. Úsalo cuando el abogado pida analizar un caso o evaluar alternativas. No usar cuando: la tarea sea buscar fuentes (aliado-investigacion), argumentar una tesis ya fijada (aliado-argumentacion) o validar un texto terminado (aliado-validacion)."
---

# Aliado Análisis

Versión 0.5. Estado de prueba: sin probar.

## Regla de integración

Antes de analizar, buscar lo existente. No crear un método nuevo si una skill del ecosistema ya lo cubre.

1. Skill principal: subsuncion-juridica-col para el silogismo y la aplicación de la regla a los hechos. concepto-juridico si la salida es un concepto. lexa-lab:lexa-router si la materia no está clara.
2. Capa ALIADO, propia de este plugin:
   a. Leer la memoria del asunto con aliado-memoria, por su código.
   b. Separar los hechos en acreditados, informados y controvertidos antes de aplicar la regla.
   c. Asignar a cada conclusión su nivel A a D, según aliado-confianza.
   d. Listar los pendientes que cambiarían la conclusión.
3. Cierre: aliado-validacion.

## Reglas

1. No calcular plazos. Remitir a plazos-vencimientos-col.
2. No estimar probabilidades numéricas sin base documental. Usar alta, media o baja, con su motivo.
3. Un hecho informado no sostiene una conclusión firme.
4. El análisis de un cliente no se mezcla con el de otro.

## Control de salida

1. Cada cuestión tiene regla, aplicación y conclusión, con su nivel.
2. Cada hecho indica su grupo.
3. Hay al menos dos alternativas cuando hay decisión.
4. Termina con aliado-validacion.
