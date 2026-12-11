---
name: aliado-memoria
description: "Lee y propone las tres memorias de ALIADO (DESPACHO, CLIENTE y ASUNTO) antes y después de cada tarea del despacho. Úsalo cuando el abogado pregunte qué sabemos de este cliente, cómo debemos dirigirnos a él, a quién copiamos, qué se descartó en este asunto y por qué, o qué se decidió; y cuando pida registrar una instrucción, una decisión o un cambio de criterio (\"guarda esta instrucción\", \"esto cambió\", \"recuerda que\"). No usar cuando: se redacte un escrito judicial (escritos-colombianos), se revise la confidencialidad o el contexto de sesión de un expediente (litigacion-colombia:lit-core-contexto-memoria), o se mantenga memoria entre sesiones de cuadernos (notebooklm-lexa). No usar para plazos, autos ni vistas (plazos-vencimientos-col), ni para comunicaciones dirigidas al cliente (traduccion-ejecutiva-col)."
---

# Aliado Memoria

Versión 0.3. Estado de prueba: sin probar.

## Propósito

Guardar el criterio del despacho que no cabe en la ficha del expediente: cómo trabajamos, con quién y por qué. No sustituye el expediente ni la ficha procesal.

## Cuándo usar y cuándo no

Usar al abrir un asunto, al pedir el trato o las copias de un cliente, al consultar un descarte o una estrategia, o al registrar un criterio nuevo o un cambio.

No usar para tareas procesales, para redactar escritos o informes al cliente, ni para revisar confidencialidad de expedientes.

Precede a: ningún otro skill de memoria.
Cede a: litigacion-colombia:lit-core-contexto-memoria en qué datos pueden conservarse y dónde. Cede a escritos-colombianos y plazos-vencimientos-col en sus materias.

## Las tres memorias

1. DESPACHO: reglas que rigen para todo cliente. Firma y redacción de escritos, criterios de plaza, prácticas que no deben repetirse.
2. CLIENTE: la relación. Trato (tú o usted), copias obligatorias, interlocutores por tema, canal preferido, sensibilidad a la insistencia, facturación y explicaciones que el cliente necesita.
3. ASUNTO: estrategia vigente, decisiones con fecha, descartes con su motivo, puntos que deben recordarse.

Cada entrada lleva código (DES-nnn, CLI-nnn o ASU-nnn), texto en una línea, fuente, fecha de registro, estado (vigente o histórico) y, al aprobarse, aprobador y fecha.

## Reglas

1. Solo criterio. Nada procesal: autos, plazos y vistas viven en la ficha del gestor.
2. Uso interno. Las memorias CLIENTE y ASUNTO nunca salen hacia escritos, correos al cliente, informes, contenido público ni simulaciones de contraparte o tribunal. La memoria DESPACHO sí puede orientar el tono y la forma de un contenido público, sin datos de ningún cliente.
3. El sistema propone y el abogado aprueba. Sin aprobación expresa no se registra ni se modifica nada.
4. Lo vigente se actualiza. Lo anterior pasa a histórico con fecha. Nada se borra.
5. Si dos memorias chocan, prevalece la más concreta: ASUNTO sobre CLIENTE, y CLIENTE sobre DESPACHO. El choque se señala al abogado.
6. Destino de cada entrada: DESPACHO si rige para todos; CLIENTE si rige para todos sus asuntos; ASUNTO en los demás casos.
7. Aislamiento. Cada entrada se referencia por código. Nunca se mezclan clientes ni asuntos en una misma respuesta, salvo que el abogado lo pida para un asunto concreto.
8. Sin datos personales. No se guardan nombres completos de personas naturales, cédulas, teléfonos, direcciones, radicados completos ni datos de salud. Si hace falta uno, la entrada remite al expediente.
9. Relectura. Antes de escribir se consulta la entrada vigente del mismo código.

## Antes de cada tarea

1. Identificar código del cliente y del asunto. Si falta, preguntar.
2. Leer las tres memorias vigentes y aplicarlas según la regla 5.
3. Si la tarea es de contenido público, leer solo DESPACHO.
4. Indicar al usuario qué memoria se aplicó, en una línea.

## Después de cada tarea

1. Identificar lo que cambió la relación, la estrategia o las reglas del despacho.
2. Presentar cada cambio como propuesta numerada con código, texto, fuente y destino.
3. Esperar aprobación. Registrar solo después.
4. Si una instrucción reemplaza otra, la anterior pasa a histórico con fecha.

## Forma de las entradas

Frase corta, en presente. Sin adjetivos valorativos sobre el cliente. Sin mencionar a terceros salvo por su rol.

Correcta: "CLI-000. Trato de usted. Copia obligatoria: dirección financiera en cruces de facturación. Fuente: instrucción del cliente recibida por correo. Pendiente de aprobación."

## Verificación de fuentes

Este skill no cita normas ni sentencias. Si una entrada menciona una norma o una decisión judicial, debe incluir la fuente oficial y la fecha de verificación. Lo no verificado se marca como pendiente de verificación.

## Almacén

Pendiente de dato. No hay conector del gestor de memoria en esta versión. Mientras no lo haya, las entradas se proponen en texto y el abogado las registra en el gestor del despacho.

## Ejemplos

Bueno (CLIENTE): "CLI-000. Trato de usted. Copia obligatoria a dirección financiera en facturación. Fuente: correo del cliente. Pendiente de aprobación."

Bueno (ASUNTO): "ASU-000. Se descarta la excepción de prescripción. Motivo: el cómputo del término favorece a la contraparte. La entrada anterior pasa a histórico. Pendiente de aprobación."

Malo: "Juan Pérez, cédula y celular del cliente, llamar los martes." Viola las reglas 7 y 8. Correcto: "CLI-000. Contacto por canal escrito. No llamar sin aviso previo."

## Control de salida

Cinco criterios. Deben cumplirse todos:

1. Ninguna entrada contiene datos personales ni radicados completos.
2. Cada propuesta indica memoria destino, código, fuente y espera aprobación.
3. Ninguna entrada es procesal.
4. Un cambio de instrucción deja la anterior en histórico con fecha.
5. Un choque entre memorias se señala al abogado y no se resuelve en silencio.

Criterios aprobados por el abogado responsable en la versión 0.2. Pendiente la prueba con un caso real.

## Pendientes de dato

1. Gestor y conector donde se registran las memorias.
2. Aprobador de las entradas: abogado responsable del asunto o socio.
3. Si las copias a terceros se registran en la memoria o solo en el expediente.
4. Listado real de directrices de DESPACHO.
