# Anexo H · Script `scripts/generar_docx.js`

Escríbelo tal cual (Write) antes del Paso 5. Requiere el paquete npm `docx` (lo busca en la carpeta de trabajo y en la instalación global; si no está, `npm install docx`). Genera un informe tamaño carta con portada compacta, títulos numerados en Cambria, texto en Calibri, paleta azul (14284B) y dorado (B08D57), mapa normativo con rol y verificación en color, citas en recuadro, historia legislativa, reglamentación, doctrina con «Dónde lo trata», advertencias destacadas, encabezado y numeración de páginas. Uso: `node generar_docx.js entrega.json [salida.docx | carpeta/]`. Avisa si `entrega.json` tiene pendientes o le falta la respuesta corta.

```javascript
#!/usr/bin/env node
/* Genera el informe .docx de investigación en el SIDN a partir de entrega.json (Anexo I).
 * Uso: node generar_docx.js entrega.json [salida.docx | carpeta/]
 * Busca el paquete npm "docx" en la carpeta de trabajo y en la instalación global.
 * Texto con **negrilla** admite ese marcado simple. Las secciones vacías no se imprimen. */
const fs = require("fs");
const path = require("path");

function cargarDocx() {
  try { return require("docx"); } catch (e) { /* sigue */ }
  try {
    const raiz = require("child_process").execSync("npm root -g").toString().trim();
    return require(path.join(raiz, "docx"));
  } catch (e) { /* sigue */ }
  console.error("FALTA EL PAQUETE docx. Ejecuta: npm install docx  (en la carpeta de trabajo) y vuelve a correr este script.");
  process.exit(3);
}
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType,
  ShadingType, AlignmentType, BorderStyle, Header, Footer, PageNumber, TabStopType,
  ExternalHyperlink, LevelFormat, VerticalAlign, TableLayoutType, Tab,
} = cargarDocx();

const [, , entrada, destino] = process.argv;
if (!entrada) {
  console.error("Uso: node generar_docx.js entrega.json [salida.docx | carpeta/]");
  process.exit(2);
}
const d = JSON.parse(fs.readFileSync(entrada, "utf8"));
// Sin destino o con una carpeta: SIDN_<tema>_<aaaa-mm-dd>.docx en /mnt/user-data/outputs/ (si existe) o en la carpeta actual.
function nombrePorDefecto() {
  const tema = String(d.titulo_corto || d.titulo || "consulta").split(/[:·]/)[0]
    .normalize("NFD").replace(/\p{M}/gu, "").toLowerCase().replace(/[^a-z0-9]+/g, "_").replace(/^_|_$/g, "").slice(0, 40);
  return `SIDN_${tema || "consulta"}_${new Date().toISOString().slice(0, 10)}.docx`;
}
let salida = destino;
if (!salida) salida = fs.existsSync("/mnt/user-data/outputs") ? "/mnt/user-data/outputs/" : "./";
if (salida.endsWith("/") || (fs.existsSync(salida) && fs.statSync(salida).isDirectory())) salida = path.join(salida, nombrePorDefecto());
if (d.pendientes?.length) {
  console.error("AVISO: entrega.json todavía tiene pendientes. Complétalos y bórralos de la lista antes de enviar:");
  d.pendientes.forEach((p) => console.error("  - " + p));
}
if (!d.respuesta_corta) console.error("AVISO: falta la respuesta corta.");

// Paleta y medidas (las mismas de la skill jurisprudencia-csj)
const AZUL = "14284B", DORADO = "B08D57", GRIS = "5B6470", TINTA = "1F2328";
const LINEA = "D9D4CA", CREMA = "F6F3EC", CREMA2 = "FBFAF7", AMBAR_F = "FFF6E5", AMBAR = "C98A1B";
const ANCHO = 9360; // carta con márgenes de 1": 12240 - 2*1440
const SANS = "Calibri", SERIF = "Cambria";

const sinBorde = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
const fina = (color = LINEA) => ({ style: BorderStyle.SINGLE, size: 4, color });
const gruesa = (color, size = 24) => ({ style: BorderStyle.SINGLE, size, color });

function runs(texto, base = {}) {
  return String(texto ?? "").split(/(\*\*[^*]+\*\*)/).filter(Boolean).map((t) =>
    t.startsWith("**") && t.endsWith("**")
      ? new TextRun({ ...base, text: t.slice(2, -2), bold: true })
      : new TextRun({ ...base, text: t }));
}
const par = (texto, o = {}) => new Paragraph({
  children: runs(texto, o.run || {}), spacing: o.spacing || { after: 120 },
  alignment: o.alignment, indent: o.indent, border: o.border, keepNext: o.keepNext, numbering: o.numbering,
});
const enlace = (texto, url, o = {}) => (url
  ? new ExternalHyperlink({ link: url, children: [new TextRun({ text: texto, style: "Hyperlink", size: o.size || 17 })] })
  : new TextRun({ text: texto, size: o.size || 17, color: GRIS }));

function celda(hijos, ancho, o = {}) {
  const parrafos = (Array.isArray(hijos) ? hijos : [hijos]).map((c) =>
    c instanceof Paragraph || c instanceof Table ? c : new Paragraph({
      children: runs(c, { size: o.size || 18, bold: o.bold, color: o.color || TINTA, font: o.font }),
      spacing: { before: 30, after: 30 },
    }));
  return new TableCell({
    children: parrafos, width: { size: ancho, type: WidthType.DXA },
    verticalAlign: o.vAlign || VerticalAlign.TOP,
    margins: o.margins || { top: 80, bottom: 80, left: 110, right: 110 },
    borders: o.borders || { top: sinBorde, left: sinBorde, right: sinBorde, bottom: fina() },
    shading: o.fondo ? { type: ShadingType.CLEAR, color: "auto", fill: o.fondo } : undefined,
  });
}
const tablaBase = (anchos, filas) => new Table({
  width: { size: anchos.reduce((a, b) => a + b, 0), type: WidthType.DXA },
  columnWidths: anchos, layout: TableLayoutType.FIXED, rows: filas,
});
const filaCabecera = (titulos, anchos) => new TableRow({
  tableHeader: true, cantSplit: true,
  children: titulos.map((h, i) => celda(h, anchos[i], { bold: true, color: "FFFFFF", size: 16, fondo: AZUL,
    vAlign: VerticalAlign.CENTER, borders: { top: sinBorde, left: sinBorde, right: sinBorde, bottom: sinBorde } })),
});
function tabla(titulos, anchos, filas) {
  return tablaBase(anchos, [filaCabecera(titulos, anchos), ...filas.map((f, n) => new TableRow({
    cantSplit: true, children: f.map((c, i) => celda(c, anchos[i], { fondo: n % 2 ? CREMA2 : undefined, size: 17 })),
  }))]);
}
function recuadro(hijos, { fondo = CREMA, barra = DORADO, margen = 160 } = {}) {
  return tablaBase([ANCHO], [new TableRow({ cantSplit: false, children: [celda(hijos, ANCHO, {
    fondo, margins: { top: margen, bottom: margen, left: 220, right: 200 },
    borders: { top: sinBorde, right: sinBorde, bottom: sinBorde, left: gruesa(barra, 24) },
  })] })]);
}

let numSeccion = 0;
function seccion(t) {
  numSeccion += 1;
  return new Paragraph({
    style: "Heading1", keepNext: true,
    border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: LINEA, space: 4 } },
    children: [
      new TextRun({ text: String(numSeccion).padStart(2, "0"), color: DORADO, bold: true }),
      new TextRun({ text: "   " + t }),
    ],
  });
}
const subtitulo = (t) => new Paragraph({ style: "Heading2", keepNext: true, children: runs(t) });
const espacio = (after = 120) => new Paragraph({ children: [], spacing: { before: 0, after } });
const nota = (t) => par(t, { run: { size: 17, color: GRIS, italics: true }, spacing: { before: 80, after: 120 } });

function colorVerificacion(v) {
  const s = String(v || "").toLowerCase();
  if (/no verificad|no coincide|roto|no abre/.test(s)) return "B42318";
  if (/corregid|manual|ocr|parcial|ficha|no le[ií]d/.test(s)) return "9A6B00";
  if (/exacta|verificad|coincide|ok/.test(s)) return "1E7B45";
  return TINTA;
}
const celdaVerif = (v, ancho, fondo) => celda(v || "", ancho, { fondo, size: 16, bold: true, color: colorVerificacion(v) });

// ---------- Contenido ----------
const cuerpo = [];

cuerpo.push(new Paragraph({
  spacing: { after: 120 },
  children: [new TextRun({ text: d.etiqueta || "INFORME DE INVESTIGACIÓN · SIDN RAMA JUDICIAL", bold: true, size: 17, color: DORADO, characterSpacing: 30 })],
}));
cuerpo.push(new Paragraph({ style: "Title", children: [new TextRun(d.titulo || "Investigación en el SIDN")] }));
if (d.subtitulo) cuerpo.push(par(d.subtitulo, { run: { color: GRIS, size: 23 }, spacing: { after: 160 } }));
cuerpo.push(new Paragraph({ children: [], spacing: { after: 240 },
  border: { bottom: { style: BorderStyle.SINGLE, size: 18, color: DORADO, space: 1 } } }));

if (d.consulta?.length) {
  const anchos = [2200, ANCHO - 2200];
  cuerpo.push(tablaBase(anchos, d.consulta.map(([k, v], i) => new TableRow({ cantSplit: true, children: [
    celda(k, anchos[0], { bold: true, color: AZUL, size: 17, fondo: CREMA,
      borders: { top: i === 0 ? fina() : sinBorde, left: sinBorde, right: sinBorde, bottom: fina() } }),
    celda(v, anchos[1], { size: 18, borders: { top: i === 0 ? fina() : sinBorde, left: sinBorde, right: sinBorde, bottom: fina() } }),
  ] }))));
  cuerpo.push(espacio(80));
}

if (d.respuesta_corta) {
  cuerpo.push(seccion(d.respuesta_titulo || "Respuesta corta"));
  cuerpo.push(recuadro([new Paragraph({
    children: runs(d.respuesta_corta, { size: 23, color: AZUL, font: SERIF }),
    spacing: { before: 0, after: 0, line: 300, lineRule: "auto" },
  })], { fondo: CREMA, barra: AZUL, margen: 200 }));
  cuerpo.push(espacio());
}

if (d.normas?.length) {
  cuerpo.push(seccion(d.normas_titulo || "Normas"));
  const anchos = [1750, 1700, 2810, 1900, 1200];
  const filas = [filaCabecera(["Norma · expedición", "Publicación", "Objeto", "Vigencia y cambios", "Verificación"], anchos)];
  d.normas.forEach((n, i) => {
    const fondo = i % 2 ? CREMA2 : undefined;
    filas.push(new TableRow({ cantSplit: true, children: [
      celda([
        ...(n.rol ? [new Paragraph({ children: [new TextRun({ text: n.rol.toUpperCase(), bold: true, size: 13, color: DORADO, characterSpacing: 20 })], spacing: { before: 30, after: 10 } })] : []),
        new Paragraph({ children: [new TextRun({ text: n.norma || "", bold: true, size: 18, color: AZUL })], spacing: { before: n.rol ? 0 : 30, after: 20 } }),
        new Paragraph({ children: [new TextRun({ text: n.expedicion || "", size: 15, color: GRIS })], spacing: { after: 30 } }),
      ], anchos[0], { fondo }),
      celda([new Paragraph({ children: [enlace(n.publicacion || "", n.url_texto, { size: 16 })], spacing: { before: 30, after: 30 } })], anchos[1], { fondo }),
      celda(n.objeto || "", anchos[2], { fondo, size: 17 }),
      celda(n.estado || "", anchos[3], { fondo, size: 16 }),
      celdaVerif(n.verificacion, anchos[4], fondo),
    ] }));
  });
  cuerpo.push(tablaBase(anchos, filas));
  cuerpo.push(d.normas_nota ? nota(d.normas_nota) : espacio());
}

if (d.citas?.length) {
  cuerpo.push(seccion("Citas listas para pegar"));
  d.citas.forEach((c) => {
    cuerpo.push(par(c.referencia, { run: { bold: true, size: 19, color: AZUL }, spacing: { before: 160, after: 80 }, keepNext: true }));
    const dentro = [];
    (c.textos || []).forEach((t, i) => {
      if (i > 0) dentro.push(new Paragraph({ children: [new TextRun({ text: "En el mismo documento:", size: 16, color: GRIS, bold: true })], spacing: { before: 120, after: 40 } }));
      dentro.push(new Paragraph({ children: runs(`«${t.cita}»`, { font: SERIF, italics: true, size: 21, color: TINTA }), spacing: { before: 0, after: 40, line: 290, lineRule: "auto" } }));
      if (t.localizador) dentro.push(new Paragraph({ children: [new TextRun({ text: t.localizador, size: 16, color: GRIS })], spacing: { after: 0 } }));
    });
    if (dentro.length) cuerpo.push(recuadro(dentro, { fondo: CREMA, barra: DORADO }));
    if (c.nota) cuerpo.push(new Paragraph({ spacing: { before: 80, after: 80 }, indent: { left: 220 }, children: [
      new TextRun({ text: "Borrador del abogado: ", bold: true, size: 17, color: DORADO }),
      ...runs(c.nota, { italics: true, size: 18, color: GRIS }),
    ] }));
  });
  cuerpo.push(espacio());
}

if (d.historia?.length) {
  cuerpo.push(seccion("Historia legislativa"));
  d.historia.forEach((h) => {
    cuerpo.push(subtitulo(`${h.norma}${h.proyecto ? " · " + h.proyecto : ""}`));
    const anchos = [4300, 2900, 2160];
    const filas = [filaCabecera(["Etapa", "Gaceta del Congreso · páginas", "Enlace"], anchos)];
    (h.etapas || []).forEach((e, i) => {
      const fondo = i % 2 ? CREMA2 : undefined;
      filas.push(new TableRow({ cantSplit: true, children: [
        celda(e.etapa || "", anchos[0], { fondo, size: 17 }),
        celda([new Paragraph({ children: [enlace(e.gaceta || "", e.url, { size: 17 })], spacing: { before: 30, after: 30 } })], anchos[1], { fondo }),
        celdaVerif(e.enlace || "", anchos[2], fondo),
      ] }));
    });
    cuerpo.push(tablaBase(anchos, filas));
    cuerpo.push(h.nota ? nota(h.nota) : espacio());
  });
}

if (d.desarrollo?.length) {
  cuerpo.push(seccion("Reglamentación, modificaciones y control constitucional"));
  d.desarrollo.forEach((g) => {
    cuerpo.push(subtitulo(g.norma));
    const anchos = [1700, 2600, 5060];
    cuerpo.push(tabla(["Tipo", "Norma o sentencia", "Qué hace (según el SIDN)"], anchos,
      (g.items || []).map((x) => [x.tipo || "", x.referencia || "", x.texto || ""])));
    cuerpo.push(g.nota ? nota(g.nota) : espacio());
  });
}

if (d.doctrina?.length) {
  cuerpo.push(seccion(d.doctrina_titulo || "Doctrina disponible en la Red de Bibliotecas"));
  const anchos = [3500, 2300, 3560];
  const filas = [filaCabecera(["Obra", "Autor · edición", "Signatura · ejemplares"], anchos)];
  d.doctrina.forEach((o, i) => {
    const fondo = i % 2 ? CREMA2 : undefined;
    const obra = [new Paragraph({ children: runs(o.titulo || "", { bold: true, size: 17, color: AZUL }), spacing: { before: 30, after: 20 } })];
    (o.indice || []).forEach((l, k) => obra.push(new Paragraph({ spacing: { after: 10 }, children: [
      new TextRun({ text: k === 0 ? "Dónde lo trata: " : "", bold: true, size: 14, color: DORADO }),
      new TextRun({ text: l, size: 15, color: TINTA })] })));
    if (o.url_tabla) obra.push(new Paragraph({ children: [enlace("Índice del libro", o.url_tabla, { size: 15 })], spacing: { before: 20, after: 30 } }));
    filas.push(new TableRow({ cantSplit: true, children: [
      celda(obra, anchos[0], { fondo }),
      celda([o.autor || "", o.edicion || ""].filter(Boolean), anchos[1], { fondo, size: 16 }),
      celda([o.signatura || "", o.ejemplares || ""].filter(Boolean), anchos[2], { fondo, size: 16 }),
    ] }));
  });
  cuerpo.push(tablaBase(anchos, filas));
  cuerpo.push(d.doctrina_nota ? nota(d.doctrina_nota) : espacio());
}

if (d.notas_uso?.length) {
  cuerpo.push(seccion("Notas para el uso"));
  d.notas_uso.forEach((n) => cuerpo.push(par(`**${n.titulo}:** ${n.texto}`, { spacing: { after: 100 } })));
}

if (d.advertencias?.length) {
  cuerpo.push(seccion("Advertencias"));
  cuerpo.push(recuadro(d.advertencias.map((a, i) => new Paragraph({
    numbering: { reference: "vinetas", level: 0 }, children: runs(a, { size: 19 }),
    spacing: { after: i === d.advertencias.length - 1 ? 0 : 80 },
  })), { fondo: AMBAR_F, barra: AMBAR }));
  cuerpo.push(espacio());
}

if (d.busqueda?.length) {
  cuerpo.push(seccion("Búsqueda realizada"));
  const anchos = [1500, 4700, 1660, 1500];
  const filas = [new TableRow({ tableHeader: true, children: ["Catálogo", "Filtros", "Resultados", "Consulta"].map((h, i) =>
    celda(h, anchos[i], { bold: true, color: AZUL, size: 16, fondo: CREMA, borders: { top: sinBorde, left: sinBorde, right: sinBorde, bottom: fina(AZUL) } })) })];
  d.busqueda.forEach((f) => filas.push(new TableRow({ cantSplit: true, children: [
    celda(f.catalogo || "", anchos[0], { size: 17 }),
    celda(f.filtros || "", anchos[1], { size: 17 }),
    celda(String(f.resultados ?? ""), anchos[2], { size: 17 }),
    celda([new Paragraph({ children: [enlace(f.enlace ? "Abrir en el SIDN" : "—", f.enlace, { size: 16 })], spacing: { before: 30, after: 30 } })], anchos[3]),
  ] })));
  cuerpo.push(tablaBase(anchos, filas));
  cuerpo.push(d.busqueda_nota ? nota(d.busqueda_nota) : espacio());
}

if (d.fuentes?.length) {
  cuerpo.push(seccion("Fuentes"));
  d.fuentes.forEach((f) => cuerpo.push(new Paragraph({
    numbering: { reference: "vinetas", level: 0 }, spacing: { after: 60 },
    children: f.url
      ? [new TextRun({ text: `${f.titulo}: `, size: 18 }), new ExternalHyperlink({ link: f.url, children: [new TextRun({ text: f.mostrar || f.url, style: "Hyperlink", size: 16 })] })]
      : [new TextRun({ text: f.titulo, size: 18 })],
  })));
}

if (d.pie) {
  cuerpo.push(new Paragraph({
    children: [new TextRun({ text: d.pie, italics: true, size: 16, color: GRIS })],
    spacing: { before: 360 },
    border: { top: { style: BorderStyle.SINGLE, size: 4, color: LINEA, space: 6 } },
  }));
}

const doc = new Document({
  creator: "SIDN Rama Judicial", title: d.titulo || "Investigación SIDN",
  styles: {
    default: { document: { run: { font: SANS, size: 21, color: TINTA }, paragraph: { spacing: { line: 264, lineRule: "auto" } } } },
    paragraphStyles: [
      { id: "Title", name: "Title", basedOn: "Normal", next: "Normal",
        run: { font: SERIF, size: 44, bold: true, color: AZUL },
        paragraph: { spacing: { before: 0, after: 100, line: 240, lineRule: "auto" }, keepNext: true } },
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: SERIF, size: 28, bold: true, color: AZUL },
        paragraph: { spacing: { before: 360, after: 160 }, keepNext: true, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: SERIF, size: 22, bold: true, color: DORADO },
        paragraph: { spacing: { before: 200, after: 100 }, keepNext: true, outlineLevel: 1 } },
      { id: "PieDePagina", name: "Pie de pagina", basedOn: "Normal", run: { font: SANS, size: 15, color: GRIS } },
    ],
  },
  numbering: { config: [{ reference: "vinetas", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•",
    alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 360, hanging: 240 } }, run: { color: DORADO } } }] }] },
  sections: [{
    properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1300, bottom: 1300, left: 1440, right: 1440, header: 600, footer: 600 } } },
    headers: { default: new Header({ children: [new Paragraph({
      tabStops: [{ type: TabStopType.RIGHT, position: ANCHO }],
      border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: LINEA, space: 4 } },
      children: [
        new TextRun({ text: "SIDN · RAMA JUDICIAL", bold: true, size: 15, color: DORADO, characterSpacing: 20 }),
        new TextRun({ children: [new Tab(), d.titulo_corto || ""], size: 15, color: GRIS }),
      ],
    })] }) },
    footers: { default: new Footer({ children: [new Paragraph({
      style: "PieDePagina", tabStops: [{ type: TabStopType.RIGHT, position: ANCHO }],
      children: [
        new TextRun({ text: "Documento de apoyo a la investigación", size: 15, color: GRIS }),
        new TextRun({ children: [new Tab(), "Página "], size: 15, color: GRIS }),
        new TextRun({ children: [PageNumber.CURRENT], size: 15, color: GRIS }),
        new TextRun({ text: " de ", size: 15, color: GRIS }),
        new TextRun({ children: [PageNumber.TOTAL_PAGES], size: 15, color: GRIS }),
      ],
    })] }) },
    children: cuerpo,
  }],
});

fs.mkdirSync(path.dirname(path.resolve(salida)), { recursive: true });
Packer.toBuffer(doc).then((b) => {
  fs.writeFileSync(salida, b);
  // Quita las entradas de carpeta del ZIP: algunos servicios en la nube no abren el .docx si las trae.
  try { require("child_process").execFileSync("zip", ["-dq", salida, "*/"], { stdio: "ignore" }); } catch (e) { /* sin zip: sigue siendo válido */ }
  console.log(`Documento generado: ${path.resolve(salida)}`);
});
```

---

