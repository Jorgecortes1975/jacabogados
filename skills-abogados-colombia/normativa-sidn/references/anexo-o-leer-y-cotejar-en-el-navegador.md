# Anexo O · Leer y cotejar en el navegador (sin canal)

Para cuando la prueba del canal falla en todos los navegadores que tienes (Anexo A, «Salidas de JavaScript»). Todo se hace en el navegador, **sin pedirle archivos al usuario**. No corren los scripts que necesitan archivos (Anexos E, F, K, L, M y N): esos pasos se hacen leyendo. El Word se genera igual, con `entrega.json` escrito a mano (Anexos H e I).

Probado el 2 dic 2026 con Claude en Chrome: Ley 1480 de 2011 en el Gestor Normativo de Función Pública (cotejo en la página) y Gaceta 626 de 2010, página 21 (lectura por imagen).

## Buscar

Igual que el Paso 2, pero solo con salidas cortas: `SIDN.resumen()` y `SIDN.detalle(n)`. No uses `exportar`, `lote` ni `traer`. Si la herramienta corta a unos 1.000 caracteres, pide menos por llamada: `SIDN.resumen(res, max)` con un `max` bajo y un `detalle(n)` cada vez.

## Normas: texto oficial en una página

1. Abre la norma en una fuente oficial que la publique como página web (Anexo D): Gestor Normativo de Función Pública, SUIN-Juriscol o Secretaría del Senado. Comprueba que el título, el número y la fecha son los de la norma que buscas.
2. Léela con la herramienta de texto de la página.
3. Coteja cada cita con este script, en esa misma página:

```javascript
const INVISIBLES = new RegExp("[" + [0x00AD, 0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF]
  .map((c) => String.fromCharCode(c)).join("") + "]", "g");
const norm = (s) => {
  s = s.normalize("NFC");
  const R = {"“": '"', "”": '"', "«": '"', "»": '"', "„": '"',
             "‘": "'", "’": "'", "–": "-", "—": "-"};
  R[String.fromCharCode(0x00A0)] = " ";
  for (const k in R) s = s.split(k).join(R[k]);
  s = s.replace(INVISIBLES, "").replace(/(\w)-\s*\n\s*(\w)/g, "$1$2").replace(/\s+/g, " ");
  return s.trim().replace(/^"+|"+$/g, "").trim();
};
const texto = norm(document.body.innerText).toLowerCase();
const citas = [
  "Pega aquí la cita 1 tal como la vas a citar",
  "Pega aquí la cita 2",
];
citas.map((c, i) => `[${i + 1}] ${texto.includes(norm(c).toLowerCase()) ? "EXACTA" : "NO ENCONTRADA"}`).join("\n");
```

4. **EXACTA** → «Cita exacta». Escribe en Advertencias: «Citas de <norma> cotejadas en la página de <fuente> (<enlace>), no en el PDF del Diario Oficial».
5. **NO ENCONTRADA** → ubica el pasaje con una frase corta: `const i = texto.indexOf(norm("frase corta").toLowerCase()); texto.slice(Math.max(0, i - 150), i + 450)`. Copia el original y vuelve a cotejar. Si no aparece, retira la cita.
6. Esas páginas traen el texto vigente con sus notas: úsalas también para la vigencia (Anexo D). Si necesitas el texto original de la norma, léelo en el PDF del SIDN, como sigue.
7. **Apoyos de las afirmaciones** (Paso 4, «Afirmaciones»): pégalos en la misma lista del script y trátalos igual. Qué cambia una ley se coteja en la página de esa ley (sus artículos), no en la de la norma que modifica.

## Gacetas, Diario Oficial e índices de libros: por imagen

El visor de PDF del navegador no les entrega texto a las herramientas: se lee la imagen.

1. Abre el PDF del SIDN en una pestaña, en la página que necesitas: `<dirección del PDF>#page=<N>&zoom=page-width`. La dirección la da `SIDN.gaceta()` o la ficha; la página de la exposición de motivos está en «Antecedentes Legislativos».
2. Toma una captura con acercamiento de cada columna o tramo que vayas a leer, y desplázate para seguir. Lee solo las páginas pertinentes.
3. Transcribe lo que vayas a citar, y los apoyos de lo que digas del documento, y revísalo contra la imagen palabra por palabra: tildes, cifras y números de artículo. Márcalo «Cotejo manual».
4. Índices de libros (`tabla_contenido`): igual, solo para los libros que vas a recomendar.

## Si un documento no abre de ninguna forma

Solo entonces pídele al usuario ese PDF, con su enlace, y sigue en modo B cuando lo adjunte. Si no puede, esa norma va como «Ficha del SIDN (texto no leído)».
