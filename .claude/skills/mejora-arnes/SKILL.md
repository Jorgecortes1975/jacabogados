---
name: mejora-arnes
description: Usar cuando el abogado pida "mejora el arnés con esta tarea" para una tarea documental recurrente del despacho. Hace una sola vuelta de Proponer, Probar y Componer con datos ficticios, controles deterministas del proyecto y revisión final del abogado responsable. No se usa para asuntos concretos ni para cambiar contenido jurídico.
---

# Mejora del arnés (una vuelta, adaptada a JAC)

## Alcance

Esta skill cambia la forma en que el agente trabaja. No cambia el contenido jurídico, la forma del entregable ni los datos de ningún cliente. Solo se aplica a tareas documentales recurrentes definidas por el abogado responsable.

## Reglas que no se negocian

1. Todas las pruebas usan datos ficticios. Ningún dato de cliente, radicado identificable o hecho de un proceso entra en las copias de prueba ni en el archivo de lecciones.
2. Ninguna cita normativa o jurisprudencial se agrega, quita o modifica por un cambio de arnés. Toda cita nueva pasa por `python3 -m normas_col consultar`, Croma o Atlas, o queda marcada como PENDIENTE DE VERIFICACIÓN.
3. Cada prueba corre los controles deterministas del proyecto: `python3 -m gauntlet_jac validar-escrito` sobre el borrador y `bin/jac prueba`. Sin esos controles, la prueba no cuenta.
4. Un defecto que aparece en una sola corrida es ruido. Ningún cambio se justifica con una sola corrida.
5. El arnés nunca cambia la forma del entregable. La forma la decide el abogado.
6. Ningún archivo del proyecto se modifica sin aprobación del abogado. Ningún commit se hace sin solicitud expresa.
7. Antes de agregar texto a CLAUDE.md, verifica que el texto no pueda ir en una skill o en un script. Si se agrega una regla, se retira otra.

## Procedimiento

Paso 0. Pide al abogado la tarea recurrente y su criterio de aceptación, según el protocolo `jac/datos/JAC-GAUNTLET-ELITE.md`. Si no hay criterio escrito, detente y pídelo.

Paso 1. Base. Copia el arnés actual a una carpeta temporal de trabajo. Corre la tarea con datos ficticios. Guarda la salida y los controles. Anota el momento exacto de la corrida en que la salida falla.

Paso 2. Proponer. Prepara dos candidatos, cada uno como cambio mínimo con su justificación ligada a un momento de la base:
Candidato A: cambia cómo trabaja el agente (orden de pasos, herramientas, revisión antes de entregar).
Candidato B: cambia qué debe revisar un experto (partes obligatorias del entregable y controles previos).
Prefiere skill, script, subagente o hook antes que texto en CLAUDE.md.

Paso 3. Probar. Corre la misma tarea ficticia con cada candidato, cada uno en su propio subagente. Ningún subagente ve el trabajo de los otros. Corre los controles deterministas sobre cada salida.

Paso 4. Componer. Presenta al abogado las tres salidas (base, A y B) con letras neutrales y sin indicar su origen. El abogado decide: conservar la base, adoptar un candidato o unir partes. Para cada decisión, cita el momento de la corrida que la justifica.

Paso 5. Reflexionar. Escribe como máximo una lección para `lecciones-del-arnes.md` con estos campos: situación (el patrón, no el caso), lección (qué cambiar y en qué pieza), evidencia (corrida y momento) y confianza (alta, media o baja). Si no hay evidencia suficiente, escribe "sin lección esta vez".

Paso 6. Presenta el resultado al abogado con las decisiones y pide aprobación antes de escribir cualquier cambio en el proyecto.

## Formato de salida para el abogado

Resultado de la base, con controles y momento de falla. Resultado de cada candidato, con controles y diferencias. Decisión tomada, con su momento de justificación. Lección propuesta o "sin lección esta vez". Pendientes de verificación, si los hay.
