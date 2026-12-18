# Anexo J · Cotejo en la página de la sentencia

Para cuando el entorno de trabajo no puede descargar el texto y no hay archivos en `providencias/`. Ejecútalo con la herramienta de JavaScript del navegador en la página del texto de la sentencia (`/relatoria/<año>/<sentencia>.htm`) ya cargada; las sentencias largas tardan unos segundos en cargar completas. Usa la misma normalización y las mismas partes del Anexo E. Si guardaste `window._t` al leer por tramos, se usa ese texto; si no, el de la página. Cambia solo la lista `citas`.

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
const crudo = (window._t || document.body.innerText).normalize("NFC");
// Partes del documento: descriptores de la relatoría, sentencia, voto particular, notas al pie
const marcas = [];
const ini = crudo.search(/Referencia\s*:|REFERENCIA\s*:|Expedientes?\s*:?\s*[TD]-|Magistrad[oa]s?\s+(?:[Pp]onente|[Ss]ustanciador)|MAGISTRAD[OA]\s+(?:PONENTE|SUSTANCIADOR)/);
let cuerpo = Math.max(ini, 0);
if (ini > 0) {
  for (const r of ["REPÚBLICA DE COLOMBIA", "CORTE CONSTITUCIONAL"]) {
    const p = crudo.lastIndexOf(r, ini);
    if (p >= 0 && ini - p < 1500) { cuerpo = p; break; }
  }
  marcas.push([0, "Descriptores de la relatoría"]);
}
marcas.push([cuerpo, "Sentencia · encabezado"]);
// Títulos: algunas sentencias traen un índice con los mismos títulos. Se ubica
// RESUELVE y cada título es el último que aparece antes del siguiente.
const tit = (p) => new RegExp("^[^\\S\\n]*(?:[IVX]+\\.?|\\d+\\.)?[^\\S\\n]*(?:" + p + ")\\b", "gm");
const ultimo = (rx, a, b) => { let r = null; for (const m of crudo.slice(a, b).matchAll(rx)) r = a + m.index; return r; };
const rk = crudo.slice(cuerpo).search(/^[^\S\n]*RESUELVE\b/m);
const tope = rk >= 0 ? cuerpo + rk : crudo.length;
let dec = ultimo(tit("DECISI[ÓO]N"), cuerpo, tope);
if (dec === null && rk >= 0) dec = tope;
const con = ultimo(tit("CONSIDERACIONES"), cuerpo, dec ?? tope);
const ant = ultimo(tit("ANTECEDENTES"), cuerpo, con ?? dec ?? tope);
for (const [p, n] of [[ant, "Antecedentes"], [con, "Consideraciones"], [dec, "Decisión"]]) if (p !== null) marcas.push([p, "Sentencia · " + n]);
const finDec = (dec ?? cuerpo) + 1;
const ax = crudo.slice(finDec).search(/^[^\S\n]*ANEXO\b/m);
if (ax >= 0) marcas.push([finDec + ax, "Anexo"]);
const v = crudo.slice(finDec).search(/^[^\S\n]*(?:SALVAMENTO|ACLARACI[ÓO]N)(?: PARCIAL)? DE(?:L)? VOTO/m);
if (v >= 0) marcas.push([finDec + v, "Voto particular"]);
const nt = crudo.slice(finDec).search(/^[^\S\n]*\[1\]/m);
if (nt >= 0) marcas.push([finDec + nt, "Notas al pie"]);
marcas.sort((a, b) => a[0] - b[0]);
const M = marcas.map(([p, n]) => [p ? norm(crudo.slice(0, p)).length : 0, n]);
const parte = (pos) => M.reduce((acc, [p, n]) => (pos >= p ? n : acc), M[0][1]);
const texto = norm(crudo).toLowerCase();
const citas = [
  "Pega aquí la cita 1 tal como va en citas.json",
  "Pega aquí la cita 2",
];
citas.map((c, i) => {
  const q = norm(c).toLowerCase();
  const pos = [];
  for (let k = texto.indexOf(q); k >= 0; k = texto.indexOf(q, k + 1)) pos.push(k);
  if (!pos.length) return `[${i + 1}] NO ENCONTRADA`;
  const partes = pos.map(parte);
  const p = partes.find((x) => x.startsWith("Sentencia")) || partes[0];
  return `[${i + 1}] EXACTA · ${p}${p.startsWith("Sentencia") ? "" : " · OJO: no es texto de la Corte"}`;
}).join("\n");
```

- **EXACTA · Sentencia · …** → pasa; registra en `citas.json` el resultado «EXACTA (cotejo en la página oficial)» y la parte.
- **EXACTA · … · OJO: no es texto de la Corte** → la frase está en los descriptores de la relatoría, en un anexo, en un voto particular o en una nota al pie. Busca el pasaje en el cuerpo o retira la cita.
- **Apoyos de las afirmaciones** (Paso 4, «Afirmaciones»): van en la misma lista. En la página de una sentencia se leen igual que las citas. En la página de una norma o en la de resultados del buscador, solo cuenta EXACTA: la parte que muestra el script no aplica.
- **NO ENCONTRADA** → ubica el pasaje con una frase corta (`norm(window._t || document.body.innerText).toLowerCase().indexOf(norm("frase corta").toLowerCase())`), lee ese tramo, copia el original y vuelve a cotejar. Si no aparece, retira la cita.
