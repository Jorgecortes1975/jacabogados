---
name: normas-col
description: Verificación de existencia y datos oficiales de normas colombianas (leyes, decretos, decretos ley, circulares) contra el catálogo del Gestor Normativo de Función Pública, con control de vigencia y alerta de derogaciones. Usar cuando se requiera confirmar que una norma existe, su fecha de expedición, su publicación o sus modificaciones registradas, antes de citarla en un escrito, concepto o informe.
---

# Normas Colombia: verificación de existencia y datos oficiales

## Conclusión operativa

Esta skill confirma que una norma existe y que los datos que el Gestor Normativo registra para ella (fecha de expedición, publicación y modificaciones) coinciden con la cita. No determina por sí sola que la norma esté vigente, ni que el artículo citado conserve su texto. Toda cita que llegue a un documento jurídico debe quedar, como mínimo, en uno de estos estados: VERIFICADA (existencia), VIGENCIA PENDIENTE (existencia confirmada, vigencia por confirmar en el texto oficial), DISCREPANTE o PENDIENTE DE VERIFICACIÓN.

## Herramientas disponibles

1. Catálogo local: `python3 -m normas_col consultar "Ley 1258 de 2008"`. Lee `normas_col/datos/catalogo_funcion_publica.json` (41 normas: 13 de la semilla original y 28 verificadas en el Gestor Normativo el 8 de diciembre de 2026) y el catálogo propio del despacho, si existe. Antes de citar, confirme la fecha de verificación de cada norma.
2. Gestor Normativo en línea: herramienta `funcion_publica_norms_search` (Croma), con filtros de tipo, número y año. Para el texto consolidado y las modificaciones completas, `funcion_publica_norm` con el `id` obtenido.
3. Confirmación de vigencia manual: `python3 -m normas_col confirmar "<cita>" --por <abogado> --fuente <fuente>`. Caduca a los 30 días.

## Procedimiento

1. Identificar la cita: tipo, número, año, y si hay fecha de expedición en el texto que la invoca.
2. Buscar en el catálogo local. Si figura, anotar `id`, `expedida`, `publicada_en` y las modificaciones registradas.
3. Si no figura en el catálogo, consultar el Gestor Normativo con el número y el año. Si la consulta no responde, la cita queda PENDIENTE DE VERIFICACIÓN.
4. Comparar la fecha citada con la fecha oficial. Si difieren, el estado es DISCREPANTE y no se corrige la cita sin revisar el texto oficial.
5. Revisar las modificaciones: si el registro anota una derogación (total o parcial), la cita requiere revisión del artículo concreto antes de usarse.
6. Registrar la vigencia solo si el abogado la confirmó en fuente oficial, con fecha y fuente.

## Reglas de cita

- La numeración de las normas se reinicia cada año. Un mismo número en otro año es una alerta, no una coincidencia.
- Una norma ausente del catálogo no está probada como inexistente. Se informa como pendiente.
- Las normas que el catálogo registra como "decreto único reglamentario" (por ejemplo, Decreto 1082 de 2015 o Decreto 1074 de 2015) deben citarse por el artículo y el libro o título concretos, y revisarse contra el texto consolidado.
- La cita de una norma debe ser la del documento oficial. Ningún dato de este catálogo se presenta como si fuera la norma misma.

## Qué no hace esta skill

- No determina vigencia ni aplicabilidad de un artículo.
- No valida la interpretación jurisprudencial de una norma.
- No sustituye la revisión del abogado responsable, cuya autorización es necesaria antes de usar cualquier cita en un documento.

## Formato del resultado

Presentar primero la conclusión: cuántas citas quedan verificadas, cuántas con vigencia pendiente, cuántas discrepantes y cuántas pendientes. Luego, cita por cita: estado, dato oficial, fuente y enlace. Sin adornos ni énfasis innecesarios.
