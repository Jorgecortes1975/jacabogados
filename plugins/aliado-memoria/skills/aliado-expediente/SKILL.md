---
name: aliado-expediente
description: "Consolida el expediente de un asunto de ALIADO: inventaria los documentos, extrae los hechos con su prueba y su nivel de certeza, detecta contradicciones y vacíos, evalúa riesgos y alternativas, valida la salida y genera un informe Word de decisión. Úsalo cuando el abogado pida revisar un expediente completo, preparar una decisión sobre un asunto, o un memorando de decisión en Word. No usar cuando: la tarea sea solo buscar un documento (aliado-indice), solo verificar citas (control-calidad-citas-col), solo redactar un escrito judicial (escritos-colombianos) o solo analizar un punto sin expediente (aliado-analisis)."
---

# Aliado Expediente

Versión 0.7. Estado de prueba: sin probar con un expediente real. El generador de Word se probó con un ejemplo sintético.

## Qué entrega

Un archivo Word (.docx) con: conclusión, hechos por grupo y nivel, alternativas con riesgos, pendientes con responsable, contradicciones, control de validación y límites. Estado PASS, CONDITIONAL o BLOCKED al inicio.

## Entradas obligatorias

1. Código del asunto (ASU-nnn). Si falta, detenerse y pedirlo.
2. Pregunta de decisión en una frase. Si falta, pedirla.
3. Fuente del expediente: carpeta de Google Drive (conector disponible), carpeta subida por el abogado, o archivos en la conversación. Una sola carpeta por asunto.

## Procedimiento

1. Inventario (solo lectura). Listar los archivos de la fuente. Clasificar por tipo: auto, demanda o escrito, prueba, correspondencia, concepto, borrador. Si hay varias versiones del mismo documento, marcar la vigente por fecha de modificación y las demás como histórico. No borrar nada.
2. Lectura dirigida. Leer primero los autos, los escritos del abogado y las pruebas. Leer borradores solo para comparar. Registrar cada hecho con su archivo y su sección.
3. Ficha de hechos. Cada hecho va en uno de cuatro grupos: acreditado (con prueba documental), informado (sin prueba aún), controvertido (la contraparte lo niega) o inferencia. Asignar nivel A a D según aliado-confianza.
4. Contradicciones. Comparar las versiones de cada persona y de cada documento. Listar cada punto con las dos fuentes. No elegir una versión sin justificarla.
5. Vacíos. Listar qué prueba falta para cada conclusión, y quién puede aportarla.
6. Riesgos y alternativas. Construir al menos dos alternativas. Para cada una: costo, plazo, riesgo probatorio, riesgo reputacional y qué información la cambiaría. Si el ecosistema tiene skills de análisis o argumentación, usarlas (lexa-lab-argumentation-chamber para la tesis, croma-pre-mortem para el riesgo). Si no están disponibles, hacer la matriz con este procedimiento.
7. Validación. Aplicar el control de salida de la sección siguiente. Asignar el estado.
8. Informe. Escribir la especificación JSON según references/esquema-informe.md y generar el Word con scripts/generar_docx.py. Guardar el archivo fuera del repositorio, en una carpeta del abogado (por ejemplo ~/aliado-salidas/ASU-nnn/). Nunca guardar expedientes ni informes dentro del repositorio de Git.
9. Entrega. Dar la ruta del archivo, el estado, los tres pendientes más importantes con su responsable y lo que no pudo verificarse. No enviar, radicar ni compartir nada.

## Control de validación

Críticas (si falla, BLOCKED):
1. Ningún dato personal completo (cédula, teléfono, dirección) en un texto que vaya a salir del despacho. Dentro del informe interno se pueden citar, marcados como reservados.
2. Ninguna norma, sentencia o cita presentada como verificada sin fuente oficial consultada. Sin consulta, nivel B como máximo.
3. Ninguna afirmación categórica sobre un hecho que la prueba no acredita. Ejemplo: "no avanzaba" cuando el hecho está informado.
4. Ninguna mezcla de datos de dos asuntos.
5. Ningún plazo presentado como vencimiento sin verificar fecha inicial y reglas de cómputo.

Mayores (si falla, CONDITIONAL):
6. Cada pendiente tiene responsable.
7. Cada cifra, fecha y hora se copia de la fuente y se verifica la aritmética.
8. Las contradicciones entre versiones están listadas.
9. La contraparte se trató en su versión más fuerte.

Menores: lenguaje claro, conclusión en la primera oración, sin expresiones de relleno.

## Reglas

1. La conclusión depende de los hechos acreditados. Un hecho informado produce una conclusión condicionada, y se dice cuál.
2. No se redacta una versión de un testigo o de una parte que no aparezca en los documentos.
3. El informe nunca se marca como aprobado. Siempre dice que requiere revisión del abogado responsable.
4. Si la fuente está vacía o no se puede leer, el informe se genera con estado BLOCKED y el motivo.

## Ejemplo

Bueno: "Hecho: la motocicleta no avanzaba al recibir el contacto. Grupo: controvertido. Medio: relatos de dos ocupantes y registro de urgencias del mismo día. Nivel: C. Qué lo cambia: la confirmación de la conductora y un testigo neutral."

Malo: "Está probado que no avanzaba y la contraparte miente." Afirma sin prueba y descalifica sin fuente.

## Integración con el ecosistema

Skills que este skill usa si existen: aliado-memoria (memoria del asunto), aliado-indice (ubicar documentos), aliado-analisis, aliado-argumentacion, aliado-validacion, aliado-redaccion (estilo del informe), cotejo-juridico-col y control-calidad-citas-col (citas), plazos-vencimientos-col (plazos). Si una no está, el procedimiento anterior se aplica igual y el informe dice qué no se usó.
