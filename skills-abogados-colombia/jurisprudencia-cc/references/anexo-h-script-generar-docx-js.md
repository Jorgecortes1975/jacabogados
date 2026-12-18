# Anexo H · Script `scripts/generar_docx.js`

Escríbelo tal cual (Write) antes del Paso 5. Requiere el paquete npm `docx`: el script lo busca en la carpeta de trabajo y en la instalación global; si no lo encuentra, ejecuta `npm install docx`. Genera un informe tamaño carta con portada compacta, títulos numerados en Cambria, texto en Calibri, paleta azul (14284B) y dorado (B08D57), tabla de sentencias con la verificación en color, citas en recuadro, advertencias destacadas, encabezado y numeración de páginas.

```javascript
#!/usr/bin/env node
/* Genera el informe .docx de jurisprudencia de la Corte Constitucional a partir de entrega.json (Anexo I).
 * Uso: node generar_docx.js entrega.json salida.docx
 * Busca el paquete npm "docx" en la carpeta de trabajo y en la instalación global.
 * Texto con **negrilla** admite ese marcado simple. Campos opcionales se omiten. */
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

const [, , entrada, salida] = process.argv;
if (!entrada || !salida) {
  console.error("Uso: node generar_docx.js entrega.json salida.docx");
  process.exit(2);
}
const d = JSON.parse(fs.readFileSync(entrada, "utf8"));

// Paleta y medidas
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
  alignment: o.alignment, indent: o.indent, border: o.border, keepNext: o.keepNext,
  keepLines: o.keepLines, numbering: o.numbering,
});

function celda(hijos, ancho, o = {}) {
  const parrafos = (Array.isArray(hijos) ? hijos : [hijos]).map((c) =>
    c instanceof Paragraph || c instanceof Table ? c : new Paragraph({
      children: runs(c, { size: o.size || 19, bold: o.bold, color: o.color || TINTA, font: o.font }),
      spacing: { before: 30, after: 30 },
    }));
  return new TableCell({
    children: parrafos, width: { size: ancho, type: WidthType.DXA },
    verticalAlign: o.vAlign || VerticalAlign.TOP,
    margins: o.margins || { top: 90, bottom: 90, left: 120, right: 120 },
    borders: o.borders || { top: sinBorde, left: sinBorde, right: sinBorde, bottom: fina() },
    shading: o.fondo ? { type: ShadingType.CLEAR, color: "auto", fill: o.fondo } : undefined,
  });
}
const tablaBase = (anchos, filas) => new Table({
  width: { size: anchos.reduce((a, b) => a + b, 0), type: WidthType.DXA },
  columnWidths: anchos, layout: TableLayoutType.FIXED, rows: filas,
});

// Recuadro de una celda con barra lateral de color (respuesta corta, citas, advertencias)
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
const espacio = (after = 120) => new Paragraph({ children: [], spacing: { before: 0, after } });

function colorVerificacion(v) {
  const s = String(v || "").toLowerCase();
  if (/no verificada/.test(s)) return "B42318";
  if (/corregida|manual/.test(s)) return "9A6B00";
  if (/exacta/.test(s)) return "1E7B45";
  return TINTA;
}

// ---------- Contenido ----------
const cuerpo = [];

// Portada compacta
cuerpo.push(new Paragraph({
  spacing: { after: 120 },
  children: [new TextRun({ text: "INFORME DE JURISPRUDENCIA · CORTE CONSTITUCIONAL", bold: true, size: 17, color: DORADO, characterSpacing: 30 })],
}));
cuerpo.push(new Paragraph({
  style: "Title",
  children: [new TextRun(d.titulo || "Jurisprudencia de la Corte Constitucional")],
}));
if (d.subtitulo) cuerpo.push(par(d.subtitulo, { run: { color: GRIS, size: 23 }, spacing: { after: 160 } }));
cuerpo.push(new Paragraph({
  children: [], spacing: { after: 240 },
  border: { bottom: { style: BorderStyle.SINGLE, size: 18, color: DORADO, space: 1 } },
}));

if (d.consulta?.length) {
  const anchos = [2200, ANCHO - 2200];
  cuerpo.push(tablaBase(anchos, d.consulta.map(([k, v], i) => new TableRow({
    cantSplit: true,
    children: [
      celda(k, anchos[0], { bold: true, color: AZUL, size: 18, fondo: CREMA,
        borders: { top: i === 0 ? fina() : sinBorde, left: sinBorde, right: sinBorde, bottom: fina() } }),
      celda(v, anchos[1], { size: 19,
        borders: { top: i === 0 ? fina() : sinBorde, left: sinBorde, right: sinBorde, bottom: fina() } }),
    ],
  }))));
  cuerpo.push(espacio(80));
}

if (d.respuesta_corta) {
  cuerpo.push(seccion("Respuesta corta"));
  cuerpo.push(recuadro([new Paragraph({
    children: runs(d.respuesta_corta, { size: 23, color: AZUL, font: SERIF }),
    spacing: { before: 0, after: 0, line: 300, lineRule: "auto" },
  })], { fondo: CREMA, barra: AZUL, margen: 200 }));
  cuerpo.push(espacio());
}

if (d.providencias?.length) {
  cuerpo.push(seccion("Sentencias"));
  const anchos = [1900, 1500, 3160, 1500, 1300];
  const cab = ["Sentencia · expediente", "Fecha · ponente", "Regla de decisión", "Sentido", "Verificación"];
  const filas = [new TableRow({
    tableHeader: true, cantSplit: true,
    children: cab.map((h, i) => celda(h, anchos[i], { bold: true, color: "FFFFFF", size: 17, fondo: AZUL,
      vAlign: VerticalAlign.CENTER, borders: { top: sinBorde, left: sinBorde, right: sinBorde, bottom: sinBorde } })),
  })];
  d.providencias.forEach((p, n) => {
    const fondo = n % 2 ? CREMA2 : undefined;
    filas.push(new TableRow({ cantSplit: true, children: [
      celda([
        new Paragraph({ children: [new TextRun({ text: p.providencia || "", bold: true, size: 19, color: AZUL })], spacing: { before: 30, after: 20 } }),
        new Paragraph({ children: [new TextRun({ text: p.radicado || "no visible en la sentencia", size: 15, color: GRIS })], spacing: { after: 30 } }),
      ], anchos[0], { fondo }),
      celda([
        new Paragraph({ children: [new TextRun({ text: p.fecha || "", size: 18 })], spacing: { before: 30, after: 20 } }),
        new Paragraph({ children: [new TextRun({ text: p.ponente || "", size: 15, color: GRIS })], spacing: { after: 30 } }),
      ], anchos[1], { fondo }),
      celda(p.regla || "", anchos[2], { fondo, size: 18 }),
      celda(p.sentido || "", anchos[3], { fondo, size: 17 }),
      celda(p.verificacion || "", anchos[4], { fondo, size: 17, bold: true, color: colorVerificacion(p.verificacion) }),
    ] }));
  });
  cuerpo.push(tablaBase(anchos, filas));
  if (d.providencias_nota) cuerpo.push(par(d.providencias_nota, { run: { size: 17, color: GRIS, italics: true }, spacing: { before: 80, after: 120 } }));
  else cuerpo.push(espacio());
}

if (d.linea?.length) {
  cuerpo.push(seccion("Línea jurisprudencial"));
  const anchos = [2500, ANCHO - 2500];
  cuerpo.push(tablaBase(anchos, d.linea.map((l) => new TableRow({ cantSplit: true, children: [
    celda(l.etiqueta || "", anchos[0], { bold: true, color: AZUL, size: 18,
      borders: { top: sinBorde, right: sinBorde, bottom: fina(), left: gruesa(DORADO, 18) } }),
    celda(l.texto || "", anchos[1], { size: 19 }),
  ] }))));
  if (d.linea_nota) cuerpo.push(par(d.linea_nota, { run: { size: 19, italics: true, color: AZUL }, spacing: { before: 120, after: 120 } }));
  else cuerpo.push(espacio());
}

if (d.citas?.length) {
  cuerpo.push(seccion("Citas listas para pegar"));
  d.citas.forEach((c) => {
    cuerpo.push(par(c.referencia, { run: { bold: true, size: 19, color: AZUL }, spacing: { before: 160, after: 80 }, keepNext: true }));
    const dentro = [];
    (c.textos || []).forEach((t, i) => {
      if (i > 0) dentro.push(new Paragraph({ children: [new TextRun({ text: "En la misma sentencia:", size: 16, color: GRIS, bold: true })], spacing: { before: 120, after: 40 } }));
      dentro.push(new Paragraph({ children: runs(`«${t.cita}»`, { font: SERIF, italics: true, size: 21, color: TINTA }), spacing: { before: 0, after: 40, line: 290, lineRule: "auto" } }));
      if (t.localizador) dentro.push(new Paragraph({ children: [new TextRun({ text: t.localizador, size: 16, color: GRIS })], spacing: { after: 0 } }));
    });
    if (dentro.length) cuerpo.push(recuadro(dentro, { fondo: CREMA, barra: DORADO }));
    // El rótulo lo pone el script: si la nota ya lo trae (una o más veces), se quita para no repetirlo.
    const nota = String(c.nota || "").replace(/^(\s*\**\s*borrador del abogado\s*\**\s*:\s*\**\s*)+/i, "").trim();
    if (nota) cuerpo.push(new Paragraph({ spacing: { before: 80, after: 80 }, indent: { left: 220 }, children: [
      new TextRun({ text: "Borrador del abogado: ", bold: true, size: 17, color: DORADO }),
      ...runs(nota, { italics: true, size: 18, color: GRIS }),
    ] }));
  });
  cuerpo.push(espacio());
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
  const anchos = [3700, 3300, 2360];
  const filas = [new TableRow({ tableHeader: true, children: ["Formulación", "Filtros", "Resultados"].map((h, i) =>
    celda(h, anchos[i], { bold: true, color: AZUL, size: 17, fondo: CREMA, borders: { top: sinBorde, left: sinBorde, right: sinBorde, bottom: fina(AZUL) } })) })];
  d.busqueda.forEach((f) => filas.push(new TableRow({ cantSplit: true, children: f.map((c, i) => celda(c, anchos[i], { size: 18 })) })));
  cuerpo.push(tablaBase(anchos, filas));
  if (d.busqueda_nota) cuerpo.push(par(d.busqueda_nota, { run: { size: 17, color: GRIS, italics: true }, spacing: { before: 80, after: 120 } }));
  else cuerpo.push(espacio());
}

if (d.fuentes?.length) {
  cuerpo.push(seccion("Fuentes"));
  d.fuentes.forEach((f) => cuerpo.push(new Paragraph({
    numbering: { reference: "vinetas", level: 0 }, spacing: { after: 60 },
    children: f.url
      ? [new TextRun({ text: `${f.titulo}: `, size: 19 }), new ExternalHyperlink({ link: f.url, children: [new TextRun({ text: f.url, style: "Hyperlink", size: 19 })] })]
      : [new TextRun({ text: f.titulo, size: 19 })],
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
  creator: "Jurisprudencia Corte Constitucional", title: d.titulo || "Jurisprudencia",
  styles: {
    default: { document: { run: { font: SANS, size: 21, color: TINTA }, paragraph: { spacing: { line: 264, lineRule: "auto" } } } },
    paragraphStyles: [
      { id: "Title", name: "Title", basedOn: "Normal", next: "Normal",
        run: { font: SERIF, size: 44, bold: true, color: AZUL },
        paragraph: { spacing: { before: 0, after: 100, line: 240, lineRule: "auto" }, keepNext: true } },
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: SERIF, size: 28, bold: true, color: AZUL },
        paragraph: { spacing: { before: 360, after: 160 }, keepNext: true, outlineLevel: 0 } },
      { id: "PieDePagina", name: "Pie de pagina", basedOn: "Normal",
        run: { font: SANS, size: 15, color: GRIS } },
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
        new TextRun({ text: "JURISPRUDENCIA CORTE CONSTITUCIONAL", bold: true, size: 15, color: DORADO, characterSpacing: 20 }),
        new TextRun({ children: [new Tab(), d.titulo_corto || ""], size: 15, color: GRIS }),
      ],
    })] }) },
    footers: { default: new Footer({ children: [new Paragraph({
      style: "PieDePagina",
      tabStops: [{ type: TabStopType.RIGHT, position: ANCHO }],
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
  try {
    require("child_process").execFileSync("zip", ["-dq", salida, "*/"], { stdio: "ignore" });
  } catch (e) { /* sin el programa zip: el archivo queda como estaba y sigue siendo válido */ }
  console.log(`Documento generado: ${path.resolve(salida)}`);
});
```



