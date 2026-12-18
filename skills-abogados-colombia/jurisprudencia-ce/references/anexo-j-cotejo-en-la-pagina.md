# Anexo J · Texto y cotejo en la página de la providencia

Bloques para la herramienta de JavaScript del navegador. Comprobados el 11-dic-2026 en Mi Relatoría y en la página del documento de SAMAI (Word y PDF). Con Claude en Chrome, la salida de JavaScript se corta cerca de los 1.000 caracteres: los bloques que producen mucho texto lo ponen en un `<article>` para leerlo con la herramienta de texto de página. Cambia solo lo que dice «cambia».

## 1 · Listar resultados (página de resultados de Mi Relatoría)

Guarda en `window._docs` la dirección de cada «Ver documento» y pone arriba de la página una lista compacta: datos de la tarjeta y el comienzo de la titulación. Léela con la herramienta de texto de página y guárdala en `otras/resultados_<n>.txt`.

```javascript
await new Promise((r) => setTimeout(r, 2500)); // la página termina de cargar
const total = (document.body.innerText.match(/Cantidad total de providencias en la b[úu]squeda:\s*(\d*)/) || [])[1];
const pag = (document.body.innerText.match(/P[áa]gina \d+ de \d+/) || [""])[0];
const links = [...document.querySelectorAll("a")].filter((a) => /Ver documento/i.test(a.textContent));
window._docs = links.map((a) => ((a.getAttribute("onclick") || "").match(/CargarVentana\('([^']+)'/) || [])[1]);
const filas = links.map((a, i) => {
  const fila = a.closest("div.row");
  const t = fila.innerText.replace(/\s+/g, " ").replace(/\s*Ver documento\s*/, "").trim();
  const tit = [];
  for (let s = fila.nextElementSibling; s && s.tagName !== "HR" && !s.querySelector?.("a[onclick*='CargarVentana']"); s = s.nextElementSibling)
    if (s.classList.contains("samai-titulacion-item")) tit.push(s.innerText.replace(/\s+/g, " ").trim());
  return `[${i}] ${t}\n    Titulación (${tit.length}): ${(tit[0] || "").slice(0, 300)}`;
});
document.getElementById("_lista")?.remove();
const art = document.createElement("article"); art.id = "_lista"; art.style.whiteSpace = "pre-wrap";
art.textContent = `Total: ${total || "en blanco (revisa la sintaxis)"} · ${pag}\n\n` + filas.join("\n\n");
document.body.prepend(art);
`${links.length} resultados en esta página; total ${total}; ${pag}. Lee la lista con la herramienta de texto de página.`
```

- «Total: en blanco» significa que la búsqueda tiene un campo o un filtro mal escrito (Anexo A), no que no haya resultados.
- La lista muestra el comienzo de la titulación. Para leerla entera (problema jurídico, extracto, nota de relatoría), lee la página completa.

## 2 · Abrir el documento n

En la misma pestaña de resultados, después del bloque 1. Cambia `n` por el número de la lista.

```javascript
const n = 0; // cambia
setTimeout(() => { location.href = window._docs[n]; }, 50);
"abriendo " + n
```

La dirección (`VerProvidencia.aspx?tokenDocumento=…`) caduca: para volver a un documento, vuelve a la búsqueda.

## 3 · Preparar el texto

En la página del documento de SAMAI o en la del texto HTML del buscador tradicional. Arma `window._t`: el cuerpo sin los números de las llamadas de nota y, al final, la línea «NOTAS AL PIE» con las notas. En SAMAI guarda además la ficha en `window._ficha`.

```javascript
window._listo = false;
const samai = /samai\.consejodeestado/i.test(location.hostname);
// en SAMAI el texto carga unos segundos después de la ficha
for (let i = 0; samai && i < 30 && !document.querySelector("section.docx > article, .vp-pdf-scroll > .vp-pdf-slot"); i++) await new Promise((r) => setTimeout(r, 1000));
const envoltura = document.querySelector(".docx-wrapper, .vp-container");
if (envoltura) { envoltura.style.display = "none"; window._ficha = document.body.innerText; envoltura.style.display = ""; }
window._enlace = (document.getElementById("LinkLabel")?.textContent || "").trim(); // enlace permanente, para Fuentes
let msg;
if (samai && !envoltura) {
  msg = "El texto del documento no cargó: espera unos segundos y repite este bloque.";
} else if (document.querySelector("section.docx > article")) {
  // Documento Word dibujado en la página: cuerpo en section.docx > article, notas en section.docx > ol > li
  const secciones = [...document.querySelectorAll("section.docx")];
  const llamadas = secciones.flatMap((s) => [...s.querySelectorAll(":scope > article sup")]).filter((s) => /^\s*\d+\s*$/.test(s.textContent));
  llamadas.forEach((s) => (s.style.display = "none"));
  const cuerpo = secciones.map((s) => s.querySelector(":scope > article")?.innerText || "").join("\n");
  llamadas.forEach((s) => (s.style.display = ""));
  const notas = secciones.flatMap((s) => [...s.querySelectorAll(":scope > ol > li")]).map((li, i) => `${i + 1} ${li.innerText.replace(/\s+/g, " ").trim()}`);
  window._t = cuerpo + (notas.length ? "\nNOTAS AL PIE\n" + notas.join("\n") + "\n" : "");
  window._listo = true;
  msg = `Word: ${window._t.length} caracteres, ${notas.length} notas al pie.`;
} else if (document.querySelector(".vp-pdf-scroll > .vp-pdf-slot")) {
  // Documento PDF: cada página se dibuja al verla; se recorren en segundo plano (unos 2 segundos por página)
  window._paginas = [];
  (async () => {
    const hojas = [...document.querySelectorAll(".vp-pdf-scroll > .vp-pdf-slot")];
    const leer = async (i, intentos) => {
      hojas[i].scrollIntoView();
      let capa;
      for (let k = 0; k < intentos && !((capa = hojas[i].querySelector(".vp-pdf-textlayer")) && capa.childElementCount); k++) await new Promise((r) => setTimeout(r, 200));
      if (intentos > 50) await new Promise((r) => setTimeout(r, 500));
      window._paginas[i] = capa ? [...capa.childNodes].map((n) => (n.nodeName === "BR" ? "\n" : n.textContent)).join("") : "";
    };
    for (let i = 0; i < hojas.length; i++) await leer(i, 50);
    // segundo intento: a veces el visor no alcanza a dibujar una página en 10 segundos
    for (let i = 0; i < hojas.length; i++) if (!window._paginas[i].trim()) await leer(i, 100);
    window._t = window._paginas.join("\n");
    window._listo = true;
  })();
  msg = `PDF de ${document.querySelectorAll(".vp-pdf-scroll > .vp-pdf-slot").length} páginas: recorriéndolas. Pregunta por window._listo cada 20 segundos.`;
} else {
  // Texto HTML del buscador tradicional (FileReferenceServlet)
  document.querySelectorAll("a.sdfootnoteanc, a[href^='#_ftn']").forEach((a) => (a.style.display = "none"));
  const primera = document.querySelector("div[id^='sdfootnote'], div[id^='ftn']");
  if (primera && !document.getElementById("_marca")) { const p = document.createElement("p"); p.id = "_marca"; p.textContent = "NOTAS AL PIE"; primera.before(p); }
  window._t = document.body.innerText;
  window._listo = true;
  msg = `HTML: ${window._t.length} caracteres${primera ? ", con notas al pie" : ""}.`;
}
msg
```

Para un PDF, pregunta hasta que esté listo:

```javascript
await new Promise((r) => setTimeout(r, 20000));
window._listo ? `Listo: ${window._t.length} caracteres en ${window._paginas.length} páginas; casi vacías: ${window._paginas.filter((p) => p.trim().length < 50).length}.` : `Van ${window._paginas.length} páginas.`
```

- Si muchas páginas salen casi vacías, el PDF es escaneado: no hay texto que cotejar; dilo y marca las citas «Cotejo manual» o «No verificada». Si son una o dos en un PDF con texto, el visor no las dibujó a tiempo (el bloque ya les da un segundo intento): vuelve a correr el bloque 3 antes de cotejar, porque una página vacía hace que sus citas salgan NO ENCONTRADA.
- **En un PDF**, las notas al pie quedan al final de cada página, sin la línea «NOTAS AL PIE», y el número de la llamada queda pegado a la palabra («(CGP)71,»). El cotejo no puede separar esas notas y las marca como parte del cuerpo (la nota 34 de una sentencia de 2025, con la referencia a SUJ-025, salió «Providencia · Consideraciones»): antes de usar una cita, mira que no sea una nota (empieza con un número y está antes del salto de página). Si una cita sale NO ENCONTRADA solo por el número pegado, cópiala del original con el número y dilo.
- **En un PDF, cada página repite su encabezado** («Radicado: … / Demandante: …») y su número, y quedan en medio de la frase que cruza de página. Una cita que cruza el salto sale NO ENCONTRADA: córtala antes del salto, o cítala en dos partes con el localizador de cada una.
- Los PDF que la relatoría migró traen al comienzo la titulación y, después de las firmas, los votos con su propia titulación. El cotejo los separa (bloque 5).

## 4 · Títulos

Ubica las partes en `window._t` (posición: título). Con eso lees por tramos (Anexo A, «Leer providencias largas»).

```javascript
const E = "[^\\S\\n]";
const esp = (w) => w.split("").join(E + "*");
const rx = new RegExp("^" + E + "*(?:[IVX]+\\.?|\\d+\\.?|[A-H]\\.)?" + E + "*(?:CONSEJO DE ESTADO|Consejer[oa] ponente|CONSEJER[OA] PONENTE|Radicaci[óo]n|Radicado|ANTECEDENTES|Antecedentes|CONSIDERACIONES|Consideraciones|" + ["FALLA", "RESUELVE"].map(esp).join("|") + "|DECIDE|DISPONE|LA SALA RESPONDE|SALVAMENTO|ACLARACI[ÓO]N|ANEXO|NOTAS AL PIE)\\b[^\\n]{0,60}", "gm");
[...window._t.matchAll(rx)].map((m) => m.index + ": " + m[0].trim().slice(0, 45)).join("\n")
```

## 5 · Cotejar

Misma normalización y mismas partes del Anexo E. Usa `window._t` (bloque 3); si no existe, el texto de la página. Cambia solo la lista `citas`.

```javascript
const INVISIBLES = new RegExp("[" + [0x00AD, 0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF].map((c) => String.fromCharCode(c)).join("") + "]", "g");
const norm = (s) => {
  s = s.normalize("NFC");
  const R = {"“": '"', "”": '"', "«": '"', "»": '"', "„": '"', "‘": "'", "’": "'", "–": "-", "—": "-"};
  R[String.fromCharCode(0x00A0)] = " ";
  for (const k in R) s = s.split(k).join(R[k]);
  s = s.replace(INVISIBLES, "").replace(/(\w)-\s*\n\s*(\w)/g, "$1$2").replace(/\s+/g, " ");
  return s.trim().replace(/^"+|"+$/g, "").trim();
};
const crudo = (window._t || document.body.innerText).normalize("NFC");
// Partes: titulación de la relatoría, providencia, firmas y lo que sigue, voto particular, anexo, notas al pie
const E = "[^\\S\\n]";
const esp = (w) => w.split("").join(E + "*");
const INI = /Consejer[oa]s?\s+[Pp]onente|CONSEJER[OA]S?\s+PONENTE|Magistrad[oa]s?\s+[Pp]onente|MAGISTRAD[OA]S?\s+PONENTE|Radicaci[óo]n\s*(?:n[úu]mero|No\.?|N[°º.]+)?\s*:|RADICACI[ÓO]N\s*(?:N[ÚU]MERO|No\.?|N[°º.]+)?\s*:|Radicado\s*(?:n[úu]mero|No\.?|N[°º.]+)?\s*:|RADICADO\s*:|Referencia\s*:|REFERENCIA\s*:/;
const tit = (p) => new RegExp("^" + E + "*(?:[IVX]+\\.?|\\d+\\.?|[A-H]\\.)?" + E + "*(?:" + p + ")\\b[^\\n]{0,60}$", "gm");
const DEC = new RegExp("^" + E + "*(?:[IVX]+\\.?|\\d+\\.?)?" + E + "*(?:" + ["FALLA", "RESUELVE", "DECIDE", "DISPONE"].map(esp).join("|") + "|LA SALA RESPONDE|La Sala responde)\\b|administrando justicia en nombre de la Rep[úu]blica", "gm");
const VOTO = new RegExp("^" + E + "*(?:SALVAMENTO|ACLARACI[ÓO]N)(?:" + E + "+PARCIAL)?" + E + "+DE(?:L)?" + E + "+VOTO", "gm");
const CIERRE = /^[^\n]{0,60}\b(?:[Cc][úu]mplase|C[ÚU]MPLASE|Remítase|REMÍTASE)\b[^\n]{0,200}$/gm;
const ANEXO = new RegExp("^" + E + "*ANEXO\\b", "gm");
const NOTAS = new RegExp("^" + E + "*NOTAS AL PIE" + E + "*$", "gm");
const busca = (rx, a, b) => { const r = new RegExp(rx.source, "gm"); r.lastIndex = a; const o = []; let m; while ((m = r.exec(crudo)) && m.index < b) { o.push([m.index, m.index + m[0].length]); if (!m[0]) r.lastIndex++; } return o; };
const todas = (rx, a, b) => busca(rx, a, b).map((x) => x[0]);
const ultima = (rx, a, b) => { const o = todas(rx, a, b); return o.length ? o[o.length - 1] : null; };
const marcas = [];
const m0 = crudo.search(INI);
let cuerpo = Math.max(m0, 0);
if (m0 > 0) {
  for (const r of ["REPÚBLICA DE COLOMBIA", "CONSEJO DE ESTADO"]) { const p = crudo.lastIndexOf(r, m0); if (p >= 0 && m0 - p < 1500) { cuerpo = p; break; } }
  if (cuerpo > 0 && norm(crudo.slice(0, cuerpo))) marcas.push([0, "Titulación de la relatoría"]);
}
const n = todas(NOTAS, cuerpo, crudo.length)[0];
const limite = n ?? crudo.length;
const decs = todas(DEC, cuerpo, limite);
const votos = todas(VOTO, Math.max(0, cuerpo - 1500), limite);
const v0 = votos.find((v) => v < cuerpo + 4000);
if (v0 !== undefined && (!decs.length || v0 < decs[0])) marcas.push([Math.min(v0, cuerpo), "Voto particular"]);
else {
  marcas.push([cuerpo, "Providencia · encabezado"]);
  const v = decs.length ? votos.find((x) => x > decs[0]) : undefined;
  const hasta = v ?? limite;
  const dec = ultima(DEC, cuerpo, hasta);
  const con = ultima(tit("CONSIDERACIONES|Consideraciones"), cuerpo, dec ?? hasta);
  const ant = ultima(tit("ANTECEDENTES|Antecedentes"), cuerpo, con ?? dec ?? hasta);
  for (const [p, nom] of [[ant, "Antecedentes"], [con, "Consideraciones"], [dec, "Decisión"]]) if (p !== null) marcas.push([p, "Providencia · " + nom]);
  const cierre = dec !== null ? busca(CIERRE, dec + 1, hasta).pop() : undefined; // la última fórmula antes del voto
  if (cierre) marcas.push([cierre[1], "Firmas y lo que sigue"]);
  const ax = todas(ANEXO, (dec ?? cuerpo) + 1, hasta)[0];
  if (ax !== undefined) marcas.push([ax, "Anexo"]);
  if (v !== undefined) marcas.push([v, "Voto particular"]);
}
if (n !== undefined) marcas.push([n, "Notas al pie"]);
marcas.sort((a, b) => a[0] - b[0]);
const M = marcas.map(([p, nom]) => [p ? norm(crudo.slice(0, p)).length : 0, nom]);
const parte = (pos) => M.reduce((acc, [p, nom]) => (pos >= p ? nom : acc), M[0][1]);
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
  const p = partes.find((x) => x.startsWith("Providencia")) || partes[0];
  return `[${i + 1}] EXACTA · ${p}${p.startsWith("Providencia") ? "" : " · OJO: no es texto de la providencia"}`;
}).join("\n")
```

- **EXACTA · Providencia · …** → pasa; registra en `citas.json` el resultado «EXACTA (cotejo en la página oficial)» y la parte.
- **EXACTA · … · OJO: no es texto de la providencia** → la frase está en la titulación de la relatoría, después de la firma, en un anexo, en un voto particular o en una nota al pie. Busca el pasaje en el cuerpo o retira la cita.
- **Apoyos de las afirmaciones** (Paso 4, «Afirmaciones»): van en la misma lista. En la página de una providencia se leen igual que las citas. Los que salen de la ficha (votos, fecha del documento) se cotejan contra `window._ficha`: ejecuta el bloque con `const crudo = window._ficha.normalize("NFC");` y solo cuenta EXACTA. En la página de una norma o en la lista de resultados, también basta con EXACTA.
- **NO ENCONTRADA** → ubica el pasaje con una frase corta (`norm(window._t).toLowerCase().indexOf(norm("frase corta").toLowerCase())`), lee ese tramo, copia el original y vuelve a cotejar. Si no aparece, retira la cita.
