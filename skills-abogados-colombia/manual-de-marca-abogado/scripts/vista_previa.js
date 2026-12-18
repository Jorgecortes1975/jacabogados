// Vista previa local de láminas de un artefacto de Diapositivas (1920 × 1080).
//
// Uso:
//   node vista_previa.js <carpeta-del-deck> <id1,id2,...> [blobs.json] [carpeta-salida]
//
// <carpeta-del-deck> contiene project/deck.css y project/slides/<id>.html.
// blobs.json (opcional) mapea los ids de /_blob/<id> a archivos locales:
//   { "73d39a6a...": "/ruta/logotipo.svg", "8b947edf...": "/ruta/retrato.png" }
// Escribe una captura por lámina (p-01.png, p-02.png...) en la carpeta de salida.
//
// Es una revisión rápida de composición: cortes, solapes, textos que saltan de línea.
// No es el visor real (las fuentes web no cargan aquí si no están instaladas en el
// sistema). Para ver el visor real, usa el emulador de artefactos si lo tienes.
let chromium;
try { ({ chromium } = require('playwright')); }
catch (e) { try { ({ chromium } = require('/opt/node-tools/node_modules/playwright')); } catch (e2) { console.error('FALTA playwright: npm install playwright'); process.exit(1); } }
const fs = require('fs'); const path = require('path');
const [root, idsArg, blobsFile, outDir = '.'] = process.argv.slice(2);
if (!root || !idsArg) { console.error('Uso: node vista_previa.js <carpeta-del-deck> <ids> [blobs.json] [salida]'); process.exit(1); }
const BLOBS = blobsFile && fs.existsSync(blobsFile) ? JSON.parse(fs.readFileSync(blobsFile, 'utf8')) : {};
const ids = idsArg.split(',');
// Base parecida a la del visor: cada <section> es una lámina de 1920 × 1080 con posición relativa.
const base = `* { margin: 0 } body { font: 32px/1.2 sans-serif } body > section { width: 1920px !important; height: 1080px !important; overflow: hidden !important; box-sizing: border-box !important; position: relative; isolation: isolate } h1 { font-size: 96px; font-weight: 600 } h2 { font-size: 64px; font-weight: 600 } h3 { font-size: 44px; font-weight: 600 } p, li, h1, h2, h3, td, th { overflow-wrap: break-word; text-wrap: pretty } table { width: 100%; border-collapse: separate; border-spacing: 0; border: solid #0003; border-width: 2px 0 0 2px } th, td { padding: .35em .6em; text-align: left; border: solid #0003; border-width: 0 2px 2px 0 }`;
let html = `<!doctype html><html><head><meta charset="utf-8"><style>${base}</style><link rel="stylesheet" href="/project/deck.css"></head><body>`;
for (const id of ids) html += fs.readFileSync(path.join(root, 'project/slides', id + '.html'), 'utf8');
html += '</body></html>';
const tipo = (f) => f.endsWith('.svg') ? 'image/svg+xml' : f.endsWith('.png') ? 'image/png' : 'image/jpeg';
(async () => {
  const b = await chromium.launch({ args: ['--host-resolver-rules=MAP * ^NOTFOUND'] });
  const ctx = await b.newContext({ javaScriptEnabled: false, viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage(); let first = true;
  await page.route('**/*', async (r) => {
    const u = new URL(r.request().url());
    if (r.request().isNavigationRequest()) { if (!first) return r.abort('aborted'); first = false; return r.fulfill({ status: 200, contentType: 'text/html', body: html }); }
    if (u.pathname === '/project/deck.css') return r.fulfill({ status: 200, contentType: 'text/css', body: fs.readFileSync(path.join(root, 'project/deck.css')) });
    const m = u.pathname.match(/^\/_blob\/([0-9a-f]+)$/);
    if (m && BLOBS[m[1]]) return r.fulfill({ status: 200, contentType: tipo(BLOBS[m[1]]), body: fs.readFileSync(BLOBS[m[1]]) });
    return r.abort('aborted');
  });
  await page.goto('http://deck.local/', { waitUntil: 'domcontentloaded', timeout: 20000 });
  // Como en el visor: los hijos absolutos que van antes del primer hijo en flujo quedan detrás.
  await page.evaluate(() => { for (const s of document.querySelectorAll('body > section')) { let flujo = false; for (const c of s.children) { if (getComputedStyle(c).position === 'absolute') { if (!flujo) c.style.zIndex = '-1'; } else flujo = true; } } });
  const secs = await page.$$('body > section');
  for (let i = 0; i < secs.length; i++) {
    await secs[i].scrollIntoViewIfNeeded(); await page.waitForTimeout(200);
    await secs[i].screenshot({ path: path.join(outDir, `p-${String(i + 1).padStart(2, '0')}.png`), animations: 'disabled' });
  }
  await b.close();
  console.log(`listo: ${secs.length} capturas en ${outDir}`);
})();
