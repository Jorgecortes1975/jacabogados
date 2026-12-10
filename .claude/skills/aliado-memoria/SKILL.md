---
name: aliado-memoria
description: Gestiona las tres memorias de ALIADO, DESPACHO, CLIENTE y ASUNTO, y las aplica al abrir un asunto. Úsalo cuando el abogado pregunte qué sabemos de este cliente, cómo debemos dirigirnos a él, a quién copiamos, qué se descartó en este asunto y por qué, o qué se decidió; y cuando pida registrar una instrucción del cliente, una decisión o un cambio de criterio ("guarda esta instrucción", "esto cambió", "recuerda que"). No usar cuando: se redacte un escrito judicial (escritos-colombianos), se revise la confidencialidad o el contexto de sesión de un expediente (litigacion-colombia:lit-core-contexto-memoria), o se mantenga memoria entre sesiones de cuadernos (notebooklm-lexa). No usar para plazos, autos ni vistas (plazos-vencimientos-col), ni para comunicaciones dirigidas al cliente (traduccion-ejecutiva-col).
---

# Aliado Memoria

Versión 0.2. Estado de prueba: sin probar. Titular: ALIADO Consultoría y Gobernanza S.A.S.

## Propósito

La memoria recoge el criterio del despacho que no cabe en la ficha del expediente: cómo trabajamos, con quién y por qué. Su valor está en evitar borradores que hay que rehacer y errores que se repiten. No sustituye el expediente ni la ficha procesal.

## Cuándo usar y cuándo no usar

Usar cuando el abogado abre un asunto, pide el trato o las copias de un cliente, consulta una estrategia o un descarte, o instruye un registro nuevo o un cambio de criterio.

No usar cuando la tarea sea procesal, redactar un escrito o un informe para el cliente, o revisar la confidencialidad de un expediente.

Precede a: ningún otro skill de memoria de la biblioteca.
Cede a: litigacion-colombia:lit-core-contexto-memoria en cuanto a qué datos pueden conservarse y dónde. Cede a escritos-colombianos y plazos-vencimientos-col en sus materias.

## Las tres memorias

1. DESPACHO: directrices que rigen para cualquier cliente. Redacción y firma de escritos, criterios de plaza, prácticas que no deben repetirse.
2. CLIENTE: la relación. Trato (tú o usted), copias obligatorias, interlocutores por tema, canal preferido, sensibilidad a la insistencia, aspectos de facturación y explicaciones que el cliente necesita.
3. ASUNTO: estrategia vigente, decisiones con fecha, descartes con su motivo y puntos que deben recordarse.

Cada entrada lleva código (DES-nnn, CLI-nnn o ASU-nnn), texto en una línea, fuente, fecha de registro, estado (vigente o histórico) y, al aprobarse, aprobador y fecha.

## Reglas

1. Solo criterio. Nada procesal: autos, plazos y vistas viven en la ficha del gestor.
2. Uso interno. Ninguna entrada pasa a escritos, correos al cliente, informes ni a simulaciones de contraparte o de tribunal.
3. Propone el sistema y aprueba el abogado. Sin aprobación expresa no se registra ni se modifica nada.
4. Lo vigente se actualiza. Lo anterior pasa a histórico con fecha. Nada se borra.
5. Si dos memorias chocan, prevalece la más concreta: ASUNTO sobre CLIENTE, y CLIENTE sobre DESPACHO. El choque se señala al abogado. No se resuelve en silencio.
6. Destino de cada entrada: DESPACHO si rige para todos; CLIENTE si rige para todos sus asuntos; ASUNTO en los demás casos.
7. Aislamiento. Cada entrada se referencia por código. Nunca se mezclan clientes ni asuntos.
8. Sin datos personales. La memoria no contiene nombres completos de personas naturales, cédulas, teléfonos, direcciones, radicados completos ni datos de salud. Cuando haga falta uno, la entrada remite al expediente.
9. Relectura. Antes de escribir se consulta la entrada vigente del mismo código, para no duplicar ni contradecir.

## Pasos

1. Identificar el código del cliente y del asunto. Si falta, preguntar. No suponer.
2. Leer las tres memorias vigentes y aplicarlas según la regla 5.
3. Para registrar una entrada: clasificarla, redactarla en una línea, indicar su fuente y presentarla como propuesta numerada.
4. Esperar la aprobación del abogado. Registrar solo después.
5. Si una instrucción reemplaza otra, la anterior pasa a histórico con fecha.
6. Al revisar correos, transcripciones o notas, listar solo lo relevante para la relación, como propuestas.
7. Cambios del propio skill: registrarlos en CHANGELOG.md, sin datos de clientes.

## Forma de las entradas

Frase corta, en presente. Sin adjetivos valorativos sobre el cliente. Sin mencionar a terceros salvo por su rol.

Forma correcta: "CLI-014. Trato de usted. Copia obligatoria: dirección financiera en cruces de facturación. Fuente: instrucción del cliente recibida por correo. Pendiente de aprobación."

## Verificación de fuentes

Este skill no cita normas ni sentencias. Si una entrada menciona una norma o una decisión judicial, debe incluir la fuente oficial y la fecha de verificación. Lo no verificado se marca como pendiente de verificación.

## Almacén

Pendiente de dato. En esta sesión no hay conector del gestor de memoria. Mientras no lo haya, las entradas se proponen en texto y el abogado las registra en el gestor del despacho.

## Ejemplos

Bueno 1 (CLIENTE): "CLI-014. Trato de usted. Copia obligatoria a dirección financiera en facturación. Fuente: correo del cliente. Pendiente de aprobación."

Bueno 2 (ASUNTO): "ASU-031. Se descarta la excepción de prescripción. Motivo: el cómputo del término favorece a la contraparte. Entrada anterior pasa a histórico con fecha de hoy. Pendiente de aprobación."

Malo: "Juan Pérez, cédula y celular del cliente, llamar los martes." Viola las reglas 7 y 8. Correcto: "CLI-014. Contacto por canal escrito. No llamar sin aviso previo."

## Control de salida

Cinco criterios de aprobación. Deben cumplirse todos:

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
4. Listado real de directrices de DESPACHO. El artículo de referencia trae ejemplos, no el listado completo.
