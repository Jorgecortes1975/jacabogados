# Lista de comprobación de los skills jurídicos

Esta lista sirve para confirmar que cada parte de los skills de `skills-abogados-colombia/` responde en su entorno. No sustituye la revisión del abogado responsable: toda cita y toda norma se verifican en la fuente oficial antes de usarse en un escrito.

## 1. Repositorio

1. En la raíz del repositorio, ejecute `python3 -m pytest -q`. Resultado esperado: 123 pruebas aprobadas.
2. Ejecute `./bin/jac prueba`. Resultado esperado: todas las comprobaciones en OK.

## 2. Generador de membrete (manual-de-marca-abogado)

1. Instale las dependencias: `npm install docx`.
2. Cree un archivo `membrete.json` con los campos descritos en `manual-de-marca-abogado/references/membrete.md`.
3. Ejecute `node manual-de-marca-abogado/scripts/generar_membrete.js membrete.json salida/`.
4. Resultado esperado: un archivo .docx en la carpeta `salida/`. Si faltan tipografías, el generador lo avisa; no es un error.

## 3. Verificador de citas (jurisprudencia-csj)

1. Extraiga el bloque de código Python del archivo `jurisprudencia-csj/references/anexo-e-script-cotejar-citas-py.md` como `cotejar_citas.py`.
2. Prepare una providencia de prueba en `providencias/` y un `citas.json` con tres citas: una literal, una con una palabra cambiada y una inventada.
3. Ejecute `python3 cotejar_citas.py citas.json providencias/`.
4. Resultado esperado: EXACTA, CASI y NO ENCONTRADA, en ese orden.
5. Advertencia conocida: en el caso CASI, el pasaje sugerido puede cortarse una palabra antes. Copie el texto completo desde la providencia oficial, no desde la sugerencia.

## 4. Búsqueda en la Corte Suprema (conector Croma)

1. Si su sesión tiene el conector Croma, busque «despido sin justa causa» en la Sala Laboral.
2. Resultado esperado: providencias con número, radicado y magistrado ponente.

## 5. Qué no está comprobado

1. La instalación dentro de su cuenta de claude.ai. Debe confirmarla viendo la tarjeta del skill.
2. Las consultas en vivo a Ojeador, SIDN, la Corte Constitucional y el Consejo de Estado.
3. Los scripts de extracción de texto y de generación de Word de las skills de jurisprudencia, que solo existen como código dentro de los anexos.
4. La licencia de los cinco skills, pendiente de confirmar con el autor.
