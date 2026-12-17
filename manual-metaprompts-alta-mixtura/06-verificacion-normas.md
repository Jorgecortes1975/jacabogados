# 06. Verificación de normas y procedimiento de confirmación

Este archivo consolida las normas citadas en el manual, su estado de verificación según las fuentes del repositorio, y el procedimiento para confirmar lo que falta. Los estados aquí son los que registran archivos concretos del repositorio, citados en la sección 1. Ninguna verificación nueva se hizo para redactar este archivo.

## 1. Fuentes de los estados

Fuente A. Catálogo local de Función Pública: normas_col/datos/catalogo_funcion_publica.json. Declara "verificado_el" 2026-10-12 y que se obtuvo vía Croma, no consultado directamente desde el entorno. Acredita existencia y datos de expedición. Su advertencia dice expresamente que no acredita vigencia y que la ausencia de una norma no prueba que no exista.

Fuente B. skills-abogados-colombia/README.md, sección de estado de verificación, fechada el 2 de noviembre de 2026. Lista las normas verificadas por existencia y las pendientes.

Las dos fuentes no coinciden del todo. La Ley 80 de 1993 figura en el catálogo y no en la fuente B. Cuando hay discrepancia, este archivo la declara y no la resuelve por su cuenta.

## 2. Convención de estados

VERIFICADA (existencia): la norma figura en el catálogo local o en la fuente B como existente. No acredita texto ni vigencia.

PENDIENTE: la norma no figura en las fuentes del repositorio o no está confirmada. No significa que no exista.

VIGENCIA VERIFICADA: solo se asigna tras consultar una fuente oficial en una fecha determinada, con enlace y fecha de consulta, y comprobar que no hay derogatorias o condicionamientos que la afecten. Ninguna norma del manual tiene hoy este estado.

TEXTO VERIFICADO: el artículo se cotejó literalmente con la fuente oficial. Ninguna norma del manual tiene hoy este estado.

## 3. Tabla de normas del manual

Verificadas por existencia (fuentes A y B): Ley 1755 de 2015, derecho de petición; Ley 1564 de 2012, Código General del Proceso; Ley 1437 de 2011, CPACA; Ley 906 de 2004, Código de Procedimiento Penal; Ley 599 de 2000, Código Penal; Decreto 2591 de 1991, tutela; Ley 1480 de 2011, Estatuto del Consumidor; Ley 1581 de 2012, habeas data y protección de datos.

Verificada por existencia solo en la fuente A: Ley 80 de 1993, Estatuto General de Contratación. El catálogo la registra con fecha de expedición 1993-10-28 y varias modificaciones posteriores, entre ellas la Ley 2294 de 2023 y la Ley 2195 de 2022. Estas modificaciones están registradas en el catálogo y no se han confirmado en el texto oficial.

Pendiente (no figura en el catálogo o no confirmada): Ley 1266 de 2008; Ley 527 de 1999; Ley 1116 de 2006; Ley 1258 de 2008; Ley 472 de 1998 (la fuente B la lista como pendiente); Ley 1474 de 2011; Ley 1778 de 2016; Ley 1751 de 2015; Ley 1563 de 2012; Ley 2220 de 2022; Ley 675 de 2001; Ley 1098 de 2006; Ley 99 de 1993; Ley 1333 de 2009; Ley 142 de 1994; Ley 1150 de 2007; Ley 712 de 2001 y Ley 2213 de 2022 (la fuente B las lista como pendientes); Código Civil, Código de Comercio y Código Procesal del Trabajo (la fuente B los lista como pendientes); Código Sustantivo del Trabajo, Estatuto Tributario, Decisión Andina 486 de 2000 y Decisión Andina 351 de 1993.

Ley 50 de 1990. Se cita en 03a solo porque la skill analisis-contratos la menciona con un fragmento del artículo 1 que dice estar verificado en SUIN. Ese dato no se confirmó en esta sesión. Su estado es PENDIENTE hasta que se cotejen el texto y la fuente.

## 4. Alertas que cambian el uso de una norma

Ley 1564 de 2012 (CGP). El catálogo registra "Derogado parcialmente Ley 2220 de 2022" y "Modificado por Ley 2113 de 2021", entre otras modificaciones. Antes de citar cualquier artículo del CGP debe confirmarse en fuente oficial si fue alterado por la Ley 2220 de 2022.

Ley 1437 de 2011 (CPACA). El catálogo registra modificaciones por la Ley 2220 de 2022, la Ley 2195 de 2022 y la Ley 2080 de 2021. Esta última declara que modifica el CPACA, pero la ficha del CPACA no la lista. Por eso la lista de modificaciones no es completa.

Ley 2502 de 2025. La fuente B advierte que el original la presentaba como vigente con sanciones desde julio de 2026, y que no pudo confirmarlo. Si un documento la cita, queda PENDIENTE sin excepción.

## 5. Procedimiento de confirmación

Paso 1. Existencia. Consultar la norma en SUIN-Juriscol, Función Pública o Diario Oficial con número, año y título. Anotar enlace y fecha de consulta. Si no aparece, marcar "no encontrada en la fuente consultada", nunca "no existe".

Paso 2. Texto. Copiar el artículo literalmente desde la fuente oficial. Si el texto está modificado, copiar el vigente y anotar la norma modificatoria.

Paso 3. Vigencia. Revisar derogatorias, modificaciones, condicionamientos por sentencias de constitucionalidad y régimen de transición aplicable a la fecha del hecho.

Paso 4. Uso. Si se cita una providencia que fundamenta la norma, verificar que la regla es ratio decidendi y no obiter (técnicas C6 y H2 de 02-tecnicas.md).

Paso 5. Registro. Actualizar la tabla con el nuevo estado, la fuente, la fecha de consulta y el responsable.

## 6. Herramientas del repositorio

Existencia y datos de una norma: python3 -m normas_col consultar "Ley 1437 de 2011". Responde solo sobre existencia. El módulo verificar.py y el archivo de confirmaciones registran vigencias confirmadas manualmente con caducidad de 30 días.

Control de citas en un escrito: python3 -m gauntlet_jac validar-escrito escrito.docx --radicado <radicado>. Es un control automático y no sustituye la revisión del abogado.

Inventario de expediente: python3 -m gauntlet_jac inventario ./expediente.

Plantilla de prueba del motor: bin/jac prueba, con escrito sintético y errores sembrados.

Si una consulta falla o la red no responde, la norma queda PENDIENTE y el fallo se registra.

## 7. Reglas de uso en un documento

Toda norma PENDIENTE lleva marca visible en el texto: "Ley X de Y, artículo [Z] [PENDIENTE DE VERIFICACIÓN DEL TEXTO Y DE LA VIGENCIA]".

Ninguna norma se presenta como vigente sin el estado VIGENCIA VERIFICADA, con fuente y fecha.

Una norma VERIFICADA (existencia) se cita indicando que solo se verificó su existencia, salvo que el texto del artículo se haya cotejado.

Si una fuente cambia, se actualizan este archivo, los meta-prompts que la citan y el registro de cambios del README.
