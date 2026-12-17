# 06. Verificación de normas y procedimiento de confirmación

Este archivo consolida las normas citadas en los meta-prompts del manual, su estado de verificación y el procedimiento para confirmarlas. Ningún estado de este archivo es una verificación nueva: son los estados que el repositorio y las skills del ecosistema registran. Lo que no figura como verificado queda PENDIENTE.

## 1. Convención de estados

VERIFICADA EXISTENCIA: el repositorio registra que la norma existe con ese número, año y título. No dice nada sobre su texto, su vigencia ni sus modificaciones.

PENDIENTE: no hay confirmación de existencia, texto o vigencia en una fuente oficial consultada. El estado PENDIENTE no significa que la norma no exista.

VIGENCIA VERIFICADA: el estado solo puede asignarse después de consultar una fuente oficial en una fecha determinada, con su enlace y la fecha de consulta, y de comprobar que no hay derogatoria, modificación o condicionamiento vigente que la afecte. Ninguna norma de este manual tiene hoy ese estado.

TEXTO VERIFICADO: el artículo citado se cotejó literalmente con la fuente oficial. Ninguna norma de este manual tiene hoy ese estado, salvo que se indique lo contrario en la tabla.

## 2. Tabla de normas del manual

Estado registrado en el repositorio: las normas marcadas como VERIFICADA EXISTENCIA se registran en las skills del ecosistema con existencia confirmada. Las demás están PENDIENTE.

Código General del Proceso, Ley 1564 de 2012: VERIFICADA EXISTENCIA. Texto: PENDIENTE. Vigencia: PENDIENTE.

Código de Procedimiento Administrativo y de lo Contencioso Administrativo, Ley 1437 de 2011: VERIFICADA EXISTENCIA. Texto: PENDIENTE. Vigencia: PENDIENTE.

Código de Procedimiento Penal, Ley 906 de 2004: VERIFICADA EXISTENCIA. Texto: PENDIENTE. Vigencia: PENDIENTE.

Código Penal, Ley 599 de 2000: VERIFICADA EXISTENCIA. Texto: PENDIENTE. Vigencia: PENDIENTE.

Decreto 2591 de 1991, reglamentario de la acción de tutela: VERIFICADA EXISTENCIA. Texto: PENDIENTE. Vigencia: PENDIENTE.

Ley 1755 de 2015, derecho de petición: VERIFICADA EXISTENCIA. Texto: PENDIENTE. Vigencia: PENDIENTE.

Ley 1581 de 2012, protección de datos personales: VERIFICADA EXISTENCIA. Texto: PENDIENTE. Vigencia: PENDIENTE.

Ley 1480 de 2011, Estatuto del Consumidor: VERIFICADA EXISTENCIA. Texto: PENDIENTE. Vigencia: PENDIENTE.

Ley 50 de 1990: existencia verificada en las skills del repositorio. Un fragmento del artículo 1 consta en la fuente consultada según esas skills. El resto del texto y la vigencia de sus artículos: PENDIENTE.

Las siguientes normas están citadas en el manual y figuran como PENDIENTE de existencia, texto y vigencia: Ley 1266 de 2008 (habeas data financiero), Ley 527 de 1999 (mensajes de datos y firma digital), Ley 1116 de 2006 (insolvencia empresarial), Ley 1258 de 2008 (sociedad por acciones simplificada), Ley 472 de 1998 (acciones populares y de grupo), Ley 1474 de 2011 (estatuto anticorrupción), Ley 1778 de 2016 (responsabilidad de personas jurídicas por corrupción transnacional), Ley 1751 de 2015 (derecho fundamental a la salud), Ley 1563 de 2012 (arbitraje), Ley 2220 de 2022, Ley 675 de 2001 (propiedad horizontal), Ley 1098 de 2006 (Código de la Infancia y la Adolescencia), Ley 99 de 1993 (medio ambiente), Ley 1333 de 2009 (procedimiento sancionatorio ambiental), Ley 142 de 1994 (servicios públicos domiciliarios), Ley 80 de 1993 (Estatuto General de Contratación de la Administración Pública), Ley 1150 de 2007, Estatuto Tributario, Código Sustantivo del Trabajo, Código de Comercio, Decisión Andina 486 de 2000 (régimen común de propiedad industrial) y Decisión Andina 351 de 1993 (derechos de autor).

Esta lista no es exhaustiva. Cualquier norma que se agregue al manual entra en estado PENDIENTE hasta su confirmación.

## 3. Procedimiento de confirmación

Paso 1. Existencia. Consultar la norma en el sistema normativo oficial (SUIN-Juriscol, Función Pública o Diario Oficial) con su número, año y título. Anotar el enlace y la fecha de consulta. Si no aparece, marcar "no encontrada en la fuente consultada", nunca "no existe".

Paso 2. Texto. Copiar el artículo citado literalmente desde la fuente. Si la fuente presenta texto con modificaciones, copiar el texto vigente y anotar las modificaciones con su norma modificatoria.

Paso 3. Vigencia. Revisar si hay derogatorias, modificaciones, condicionamientos (sentencias de constitucionalidad que declaren exequibilidad condicionada, inexequibilidad o nulidad) y el régimen de transición aplicable a la fecha del hecho.

Paso 4. Uso. Verificar que la providencia citada, si la hay, dice lo que se le atribuye y que la regla extraída es ratio decidendi y no obiter dictum (técnica C6 y H2 de 02-tecnicas.md).

Paso 5. Registro. Actualizar la tabla de este archivo con el nuevo estado, la fuente, la fecha de consulta y el responsable de la verificación.

## 4. Herramientas del repositorio

Existencia de una norma: python3 -m normas_col consultar "Ley 1437 de 2011". Esta herramienta responde solo sobre existencia, nunca sobre vigencia. Su resultado caduca a los 30 días y debe reconfirmarse.

Control de calidad de citas en un escrito: python3 -m gauntlet_jac validar-escrito escrito.docx --radicado <radicado>. Es un control automático y no sustituye la revisión del abogado.

Inventario documental de un expediente: python3 -m gauntlet_jac inventario ./expediente.

Plantilla de prueba del motor: bin/jac prueba, con escrito sintético y errores sembrados.

Las herramientas consultan fuentes externas solo cuando la red del entorno lo permite. Si una consulta falla, la norma queda PENDIENTE y el fallo se registra.

## 5. Reglas de uso en un documento

Ninguna norma se cita en un escrito con su estado PENDIENTE sin marca visible. Forma aceptada: "Ley 1564 de 2012, artículo [X] [PENDIENTE DE VERIFICACIÓN DEL TEXTO Y DE LA VIGENCIA]".

Ninguna norma se presenta como vigente sin el estado VIGENCIA VERIFICADA, con fuente y fecha.

Las normas del repositorio con estado VERIFICADA EXISTENCIA se citan indicando que solo se verificó su existencia cuando el texto del artículo no se ha cotejado.

Si una norma cambia de estado en el futuro, se actualizan este archivo, los meta-prompts que la citan y el registro de cambios del README.
