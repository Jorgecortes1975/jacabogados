#!/usr/bin/env node
// Membrete en Word sacado de la página de papelería del manual de marca terminado.
// Uso: node generar_membrete.js membrete.json <carpeta de salida>
const fs = require('fs');
const path = require('path');

function cargarDocx() {
  const rutas = ['docx', path.join(process.cwd(), 'node_modules', 'docx')];
  try { rutas.push(path.join(require('child_process').execSync('npm root -g').toString().trim(), 'docx')); } catch (e) {}
  for (const r of rutas) { try { return require(r); } catch (e) {} }
  console.error('FALTA EL PAQUETE docx: ejecuta "npm install docx" en la carpeta de trabajo y vuelve a correr este script.');
  process.exit(2);
}
const D = cargarDocx();
const { Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, WidthType, ShadingType, AlignmentType,
  BorderStyle, Header, Footer, PageNumber, VerticalAlign, CharacterSet, TabStopType } = D;

const [entrada, salida = '.'] = process.argv.slice(2);
if (!entrada) { console.error('Uso: node generar_membrete.js membrete.json <carpeta de salida>'); process.exit(1); }
const base = path.dirname(path.resolve(entrada));
const M = JSON.parse(fs.readFileSync(entrada, 'utf8'));
const avisos = [];
const falta = v => !v || /por completar/i.test(String(v));

// ---------- Sistema del manual ----------
const hx = h => String(h || '').replace('#', '').toUpperCase();
const col = Object.fromEntries(Object.entries(M.colores || {}).map(([k, v]) => [k, hx(v)]));
const C = { texto: col.texto || '1F2328', principal: col.principal || col.texto || '1F2328', acento: col.acento || col.principal || '1F2328',
  soporte: col.soporte || 'EEEEEE', tenue: col.tenue || '6B7280', linea: col.linea || 'C9CCD1' };

const incrustadas = [];
function fuente(rol, respaldoPorDefecto) {
  const f = (M.fuentes || {})[rol];
  if (!f) return null;
  if (f.archivo) {
    const ruta = path.resolve(base, f.archivo);
    if (fs.existsSync(ruta)) { incrustadas.push({ name: f.nombre, data: fs.readFileSync(ruta), characterSet: CharacterSet.ANSI }); return f.nombre; }
    avisos.push(`No encontré ${f.archivo}: ${rol} va en ${f.respaldo || respaldoPorDefecto}.`);
  } else if (f.nombre) {
    avisos.push(`${f.nombre} no va incrustada: en un computador sin ella, Word mostrará otra. Va en ${f.respaldo || respaldoPorDefecto}.`);
  }
  return f.respaldo || respaldoPorDefecto;
}
const FT = fuente('titulares', 'Georgia') || 'Georgia';
const FX = fuente('texto', 'Calibri') || 'Calibri';
const FD = fuente('datos', 'Consolas') || FX; // sin tercera familia en el manual, los datos van en la de texto

function imagen(ruta, anchoCm, altoCm) {
  if (!ruta) return null;
  const abs = path.resolve(base, ruta);
  if (!fs.existsSync(abs)) { avisos.push(`No encontré la imagen ${ruta}.`); return null; }
  if (!/\.png$/i.test(abs)) { avisos.push(`${ruta}: el membrete necesita PNG. Convierte el SVG a PNG.`); return null; }
  const px = cm => Math.round(cm / 2.54 * 96);
  return new ImageRun({ type: 'png', data: fs.readFileSync(abs), transformation: { width: px(anchoCm), height: px(altoCm) } });
}

const E = M.encabezado || {};
const marca = E.marca || 'Por completar';
const descriptor = E.descriptor || '';
const firma = M.firma || {};
const mono = M.monograma || {};
const recurso = M.recurso || {};

// ---------- Piezas ----------
const r = (text, o = {}) => new TextRun({ text: String(text ?? ''), font: o.font || FX, size: o.size || 23, bold: o.bold, italics: o.italics,
  color: o.color || C.texto, allCaps: o.caps, characterSpacing: o.spacing, superScript: o.sup });
const par = (runs, o = {}) => new Paragraph({ children: [].concat(runs), alignment: o.align, style: o.style,
  spacing: { before: o.before ?? 0, after: o.after ?? 0, line: o.line }, border: o.border, indent: o.indent, keepNext: o.keepNext,
  tabStops: o.tabs });
const nada = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
const sinBordes = { top: nada, bottom: nada, left: nada, right: nada, insideHorizontal: nada, insideVertical: nada };
const celda = (hijos, o = {}) => new TableCell({ children: hijos, width: { size: o.w, type: WidthType.DXA }, verticalAlign: o.v || VerticalAlign.CENTER,
  shading: o.fill ? { fill: o.fill, type: ShadingType.CLEAR, color: 'auto' } : undefined,
  borders: { top: nada, bottom: nada, left: nada, right: nada }, margins: o.m || { top: 0, bottom: 0, left: 0, right: 0 } });

// Papel y márgenes (twips): carta 21,59 × 27,94 cm; oficio 21,59 × 33,02 cm
const papel = (M.papel || 'carta').toLowerCase() === 'oficio' ? { width: 12240, height: 18720 } : { width: 12240, height: 15840 };
const margen = { top: 2400, bottom: 1500, left: 1701, right: 1418, header: 680, footer: 560 };
const ancho = papel.width - margen.left - margen.right;
const anchoCm = ancho / 567;

// Logotipo: como lo define el manual (separador solo si el manual lo tiene)
const logotipo = (tam) => [
  r(marca, { font: FT, size: tam, color: C.principal }),
  ...(descriptor ? [
    ...(E.separador ? [r(`  ${E.separador}  `, { size: Math.round(tam * 0.38), color: E.color_separador === 'texto' ? C.tenue : C.acento })] : [r('   ')]),
    r(descriptor, { font: FD, size: Math.round(tam * 0.38), color: C.tenue, caps: E.descriptor_versalitas !== false, spacing: 40 })] : [])
];

// Monograma: imagen del manual (preferida) o, si no hay, texto en su cuadro
const anchoMono = 1050;
function celdaMonograma() {
  const img = imagen(mono.imagen, mono.ancho_cm || 1.75, mono.alto_cm || mono.ancho_cm || 1.75);
  if (img) return celda([par(img, { align: AlignmentType.RIGHT })], { w: anchoMono, v: VerticalAlign.BOTTOM });
  if (mono.texto) {
    avisos.push('El monograma va como texto: pasa su PNG (monograma.imagen) para que salga con su forma.');
    return celda([par(r(mono.texto, { font: FT, size: 34, color: C.texto }), { align: AlignmentType.CENTER })],
      { w: anchoMono, fill: C.soporte, m: { top: 140, bottom: 140, left: 60, right: 60 } });
  }
  return null;
}
const cMono = celdaMonograma();

// Línea del encabezado o del pie: el recurso gráfico del manual, o una línea fina si no hay
const enEncabezado = ['encabezado', 'los dos'].includes(recurso.donde || 'encabezado');
const enPie = ['pie', 'los dos'].includes(recurso.donde || '');
const lineaRecurso = (lugar) => {
  const img = imagen(recurso.imagen, anchoCm, recurso.alto_cm || 0.45);
  if (img) return par(img, { before: lugar === 'pie' ? 0 : 160, after: lugar === 'pie' ? 80 : 0 });
  return null;
};
const lineaFina = (color) => par(r(''), { after: 0, border: { bottom: { color, space: 8, style: BorderStyle.SINGLE, size: 4 } } });

const encabezadoPrimera = new Header({ children: [
  new Table({ width: { size: ancho, type: WidthType.DXA }, columnWidths: cMono ? [ancho - anchoMono, anchoMono] : [ancho], borders: sinBordes,
    rows: [new TableRow({ children: [
      celda([par(logotipo(40), {}), ...(E.linea_secundaria ? [par(r(E.linea_secundaria, { font: FD, size: 15, color: C.tenue }), { before: 60 })] : [])],
        { w: cMono ? ancho - anchoMono : ancho, v: VerticalAlign.BOTTOM }),
      ...(cMono ? [cMono] : [])] })] }),
  (enEncabezado && lineaRecurso('encabezado')) || lineaFina(C.texto)
] });

const encabezadoSiguientes = new Header({ children: [
  par(logotipo(26), { border: { bottom: { color: C.linea, space: 6, style: BorderStyle.SINGLE, size: 4 } } })
] });

// Pie: solo los datos que existen; la tarjeta profesional no se repite si ya va en la firma
let datosPie = ((M.pie && M.pie.datos) || []).filter(d => {
  if (falta(d)) return false;
  if (!falta(firma.tarjeta_profesional) && /\bT\.?\s?P\.?\b|tarjeta profesional/i.test(d)) { avisos.push('Quité la tarjeta profesional del pie: ya va en la firma.'); return false; }
  return true;
});
const formatoPagina = (M.pie && M.pie.paginacion) || 'n / N';
const numeroPagina = () => formatoPagina === 'Página n de N'
  ? [r('Página ', { font: FD, size: 14, color: C.tenue }), new TextRun({ children: [PageNumber.CURRENT], font: FD, size: 14, color: C.texto }),
     r(' de ', { font: FD, size: 14, color: C.tenue }), new TextRun({ children: [PageNumber.TOTAL_PAGES], font: FD, size: 14, color: C.tenue })]
  : [new TextRun({ children: [PageNumber.CURRENT], font: FD, size: 14, color: C.texto }), r(' / ', { font: FD, size: 14, color: C.tenue }),
     new TextRun({ children: [PageNumber.TOTAL_PAGES], font: FD, size: 14, color: C.tenue })];
const pie = () => new Footer({ children: [
  ...(enPie ? [lineaRecurso('pie')].filter(Boolean) : []),
  par([r(datosPie.join('   ·   '), { font: FD, size: 14, color: C.tenue }), r('\t'), ...numeroPagina()],
    { tabs: [{ type: TabStopType.RIGHT, position: ancho }], border: enPie ? undefined : { top: { color: C.linea, space: 8, style: BorderStyle.SINGLE, size: 4 } } })
] });

// ---------- Estilos reutilizables (aparecen en la galería de estilos de Word) ----------
const estilos = {
  default: { document: { run: { font: FX, size: 23, color: C.texto }, paragraph: { spacing: { line: 336, after: 160 } } } },
  paragraphStyles: [
    { id: 'Cuerpo', name: 'Cuerpo', basedOn: 'Normal', run: { font: FX, size: 23 }, paragraph: { alignment: AlignmentType.JUSTIFIED, spacing: { line: 336, after: 160 } } },
    { id: 'Seccion', name: 'Sección', basedOn: 'Normal', next: 'Cuerpo', run: { font: FT, size: 30, color: C.principal }, paragraph: { spacing: { before: 320, after: 120 }, keepNext: true } },
    { id: 'Etiqueta', name: 'Etiqueta', basedOn: 'Normal', run: { font: FD, size: 15, color: C.tenue, allCaps: true, characterSpacing: 30 }, paragraph: { spacing: { after: 20 } } },
    { id: 'Cita', name: 'Cita', basedOn: 'Normal', run: { font: FX, size: 21, italics: true }, paragraph: { indent: { left: 709, right: 709 }, spacing: { line: 300, after: 160 },
      border: { left: { color: C.linea, space: 12, style: BorderStyle.SINGLE, size: 12 } } } }
  ]
};

// ---------- Cuerpo de muestra ----------
const ciudad = M.ciudad || '[Ciudad]';
const romanos = ['I', 'II', 'III', 'IV', 'V', 'VI'];
const numero = n => ({ ninguna: '', corchetes: `[${String(n).padStart(2, '0')}]  `, romano: `${romanos[n - 1]}.  ` }[M.numeracion] ?? `${n}.  `);
const seccion = (n, titulo) => par([...(numero(n) ? [r(numero(n), { font: FD, size: 18, color: C.tenue })] : []), r(titulo, { font: FT, size: 30, color: C.principal })], { style: 'Seccion' });
const etiquetaValor = (e, v) => new TableRow({ children: [
  celda([par(r(e, { font: FD, size: 15, color: C.tenue, caps: true }))], { w: 2200, v: VerticalAlign.TOP, m: { top: 20, bottom: 20, left: 0, right: 120 } }),
  celda([par(r(v))], { w: ancho - 2200, v: VerticalAlign.TOP, m: { top: 20, bottom: 20, left: 0, right: 0 } })] });

const cuerpo = [
  par(r(`${ciudad}, [fecha]`), { before: 240, after: 280 }),
  par(r('Señor(a)'), {}), par(r('[Juez o destinatario]', { bold: true }), {}), par(r('[Despacho]'), {}), par(r(ciudad), { after: 240 }),
  new Table({ width: { size: ancho, type: WidthType.DXA }, columnWidths: [2200, ancho - 2200], borders: sinBordes,
    rows: [etiquetaValor('Referencia', '[Clase de proceso]'), etiquetaValor('Demandante', '[Nombre]'), etiquetaValor('Demandado', '[Nombre]'),
      etiquetaValor('Radicado', '[00000-00-00-000-0000-00000-00]'), etiquetaValor('Asunto', '[Qué se presenta]')] }),
  par(r(''), { after: 120, border: { bottom: { color: C.linea, space: 8, style: BorderStyle.SINGLE, size: 4 } } }),
  par(r('[Saludo y presentación: quién actúa y en nombre de quién.]'), { style: 'Cuerpo', before: 200 }),
  seccion(1, 'Hechos'), par(r('[Primer hecho.]'), { style: 'Cuerpo' }),
  seccion(2, 'Pretensiones'), par(r('[Primera pretensión.]'), { style: 'Cuerpo' }),
  seccion(3, 'Fundamentos'), par(r('[Norma o sentencia y su aplicación al caso.]'), { style: 'Cuerpo' }),
  par(r('«[Cita textual cotejada, con su fuente.]»', { italics: true, size: 21 }), { style: 'Cita' }),
  par(r('Atentamente,'), { before: 360, after: 600 }),
  par(r(firma.nombre || '[Nombre]', { font: FT, size: 28, color: C.principal }), {}),
  ...(firma.cargo ? [par(r(firma.cargo, { font: FD, size: 15, color: C.tenue, caps: true }), {})] : []),
  par(r(falta(firma.tarjeta_profesional) ? 'T.P. [número] del C. S. de la J.' : firma.tarjeta_profesional, { font: FD, size: 16, color: C.tenue }), {})
];

// ---------- Documento ----------
const doc = new Document({
  creator: marca, title: `Membrete · ${marca}`, styles: estilos,
  ...(incrustadas.length ? { fonts: incrustadas } : {}),
  sections: [{
    properties: { titlePage: true, page: { size: papel, margin: margen } },
    headers: { first: encabezadoPrimera, default: encabezadoSiguientes },
    footers: { first: pie(), default: pie() },
    children: cuerpo
  }]
});

const slug = s => String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^A-Za-z0-9]+/g, '_').replace(/^_|_$/g, '');
fs.mkdirSync(salida, { recursive: true });
const ruta = path.join(salida, `Membrete_${slug(firma.nombre || marca)}.docx`);
Packer.toBuffer(doc).then(b => {
  fs.writeFileSync(ruta, b);
  console.log('LISTO'); console.log(ruta);
  for (const a of avisos) console.log('AVISO: ' + a);
}).catch(e => { console.error('ERROR: ' + e.message); process.exit(1); });
