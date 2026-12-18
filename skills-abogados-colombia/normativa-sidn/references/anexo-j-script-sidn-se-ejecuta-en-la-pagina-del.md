# Anexo J · Script `SIDN` (se ejecuta en la página del SIDN)

Pégalo completo en la herramienta de JavaScript del navegador, en una página de https://sidn.ramajudicial.gov.co.

| Función | Qué hace |
|---|---|
| `await SIDN.buscar(catalogo, filtros)` | Una búsqueda en «normas», «libros» o «revistas» |
| `await SIDN.buscarVarias(catalogo, [filtros, ...])` | Varias formulaciones a la vez; une sin repetir y guarda el total de cada una |
| `await SIDN.fichas(["Ley 1328 de 2009", "Constitución Política", ...])` | Fichas por nombre; informa las que no están en el SIDN |
| `await SIDN.panorama({Tema, Titulo, Autor})` | Totales del mismo filtro en los tres catálogos |
| `SIDN.resumen(res, max)` · `SIDN.detalle(n)` | Lectura corta · ficha completa del resultado n |
| `await SIDN.pagina(n)` | Suma la página n de la última `buscar` |
| `SIDN.enlacesDudosos(res)` | Enlaces de las fichas que no corresponden a su texto |
| `await SIDN.gaceta(número, año)` | Ruta oficial de una Gaceta del Congreso, con tamaño y partes |
| `await SIDN.existe(url)` | Tamaño en bytes si el archivo existe; 0 si no |
| `await SIDN.lote([url, ...])` · `await SIDN.lote()` | Trae varios archivos por llamada, partidos si hace falta; sin argumentos sigue con lo que falte |
| `await SIDN.traer(url, parte)` | Una parte de un archivo |
| `SIDN.exportar(nombre, parte, res)` | Una búsqueda completa como JSON, por el mismo canal |

En cada entrada de las secciones de una norma, `coincide` vale `true` (el archivo corresponde al texto), `false` (no corresponde: no lo uses) o `null` (no se puede saber).

```javascript
/* SIDN · búsqueda y extracción. Pégalo completo en la herramienta de JavaScript
   del navegador, en cualquier página de https://sidn.ramajudicial.gov.co.
   Queda disponible window.SIDN mientras no se recargue la página. */
window.SIDN = (() => {
  const RUTAS = {
    normas: "/Legislacion/BusquedaExtendidaFuenteNormativa",
    libros: "/Libro/BusquedaExtendidaLibros",
    revistas: "/Revista/BusquedaExtendidaRevistas",
  };
  const BASE = {
    normas: { TipoNorma_Id: "", NumeroNorma: "", Anno: "", EntidadGeneradora_Id: "", Titulo: "", Tema: "",
      FuenteOficialPublicacion_Id: "", FechaFuentePublicacion: "", OrderBy: "Titulo", OrderType: "Ascendente", NumeroResultados: "20" },
    libros: { BibliotecaRed: "-1", Titulo: "", Autor: "", AutorCorporativo: "", Traductor: "", Tema: "", Editorial: "",
      Anno: "", Serie: "", ISBN: "", OrderBy: "Titulo", OrderType: "Ascendente", NumeroResultados: "20" },
    revistas: { BibliotecaRed: "-1", Titulo: "", Tema: "", Autor: "", Anno: "", Editorial: "", Serie: "",
      AutorCorporativo: "", ISSN: "", OrderBy: "Titulo", OrderType: "Ascendente", NumeroResultados: "20" },
  };
  const TIPOS_NORMA = { "acta": 5, "acto legislativo": 3, "acuerdo": 15, "boletin": 22, "carta circular": 10,
    "certificacion": 32, "circular": 11, "circular externa": 12, "circular presidencial": 30, "constitucion politica": 1,
    "decision": 8, "decreto": 7, "decreto ley": 25, "directiva ministerial": 24, "directiva presidencial": 2,
    "documento": 13, "documento conpes": 31, "escritura publica": 9, "instruccion administrativa": 20, "ley": 14,
    "objeciones presidenciales": 18, "ordenanza": 21, "otras directivas": 17, "plan sectorial de desarrollo": 29,
    "proyecto de acto legislativo": 16, "proyecto de ley": 19, "proyecto de ley estatutaria": 27,
    "proyecto de ley organica": 33, "resolucion": 4, "resolucion ejecutiva": 26, "resolucion organica": 6,
    "constitucion": 1, "ley estatutaria": 14, "ley organica": 14 };
  const ORIGEN = "https://sidn.ramajudicial.gov.co";
  const TAM = 480000; // bytes por parte en traer(): la salida de una llamada no debe pasar de ~700.000 caracteres
  const sinTilde = (s) => String(s || "").normalize("NFD").replace(/\p{M}/gu, "").toLowerCase().trim();
  const limpio = (s) => String(s || "").replace(/\s+/g, " ").trim();
  const url = (h) => (h && h !== "#" ? encodeURI(decodeURI(new URL(h.trim(), ORIGEN).href)) : null);

  function coincide(texto, u) {
    // ¿El archivo enlazado corresponde a lo que dice el texto? true / false / null (no se puede saber)
    if (!u) return null;
    const archivo = sinTilde(decodeURI(u).split("/").pop());
    const g = texto.match(/Gaceta\s+(?:No\.?\s*)?(\d+)\s*\/\s*(\d{4})/i);
    const ga = archivo.match(/gc\s*0*(\d+)\s+de\s+(\d{4})/);
    if (g && ga) return +g[1] === +ga[1] && g[2] === ga[2];
    const s = texto.match(/\b(C|T|SU|A)[-\s]?(\d+)\s*[-\/]\s*(\d{2,4})\b/);
    if (s && /jurisprudencia/i.test(decodeURI(u))) {
      const anno = s[3].slice(-2);
      return new RegExp(`${s[1].toLowerCase()}-?0*${+s[2]}-(19|20)?${anno}\\b`).test(archivo);
    }
    const n = sinTilde(texto).match(/^(ley|decreto|resolucion|acto legislativo|acuerdo|circular)(?: ley)?\s+(\d+)\s+de\s+(\d{4})/);
    if (n) return new RegExp(`^${n[1].split(" ")[0]}\\b.*?\\b0*${+n[2]}\\s+(de|del)\\s+${n[3]}`).test(archivo);
    return null;
  }

  function campos(nodo) {
    // "<b>Etiqueta: </b>valor" -> {Etiqueta: valor}
    const out = {};
    let clave = null;
    nodo.childNodes.forEach((n) => {
      if (n.nodeName === "B" || n.nodeName === "STRONG") { clave = limpio(n.textContent).replace(/:$/, ""); out[clave] = ""; }
      else if (n.nodeName === "BR") { if (clave && out[clave]) clave = null; } // "<b>Vigencia: </b><br>texto"
      else if (clave) out[clave] = limpio(out[clave] + " " + n.textContent);
    });
    return out;
  }

  function norma(it) {
    const r = { id: it.querySelector("input[type=checkbox]")?.value || null };
    r.norma = limpio(it.querySelector(".text-normatividad h6 b, h6 b")?.textContent);
    r.texto_completo = url(it.querySelector(".img-busquedaMaterial a")?.getAttribute("href"));
    const bloques = [...it.querySelectorAll(".textoMaterial")];
    Object.assign(r, campos(bloques[0] || it));
    if (r["Pág."]) { r["Publicado en"] = `${r["Publicado en"] || ""}, pág. ${r["Pág."]}`; delete r["Pág."]; }
    r.secciones = {};
    let actual = null;
    bloques.slice(1).forEach((b) => {
      const soloTitulo = b.querySelectorAll("h6").length === 1 && b.querySelector("h6 > b") && !b.querySelector("a, span");
      if (soloTitulo) { actual = limpio(b.textContent).replace(/:$/, ""); r.secciones[actual] = []; return; }
      const destino = actual ? r.secciones[actual] : (r.secciones["Otros"] = r.secciones["Otros"] || []);
      b.querySelectorAll("span, a").forEach((e) => {
        if (e.nodeName === "SPAN" && e.closest("a")) return;
        const texto = limpio(e.textContent);
        if (!texto) return;
        const u = e.nodeName === "A" ? url(e.getAttribute("href")) : null;
        destino.push({ texto, url: u, coincide: coincide(texto, u) });
      });
    });
    const obs = it.innerHTML.indexOf("Observaciones");
    const info = [...it.querySelectorAll("a")].find((a) => /infograf/i.test(a.textContent));
    if (info) r.infografia = url(info.getAttribute("href"));
    if (obs < 0) delete r.Observaciones;
    r.temas = [...it.querySelectorAll(".temaMaterial a")].map((a) => limpio(a.textContent)).filter(Boolean);
    r.posicion = limpio(it.querySelector("label.checkbox-inline .bold")?.textContent);
    return r;
  }

  function libro(it, tipo) {
    const r = { id: it.querySelector("input[type=checkbox]")?.value || null };
    const encabezado = it.querySelector(".img-busquedaMaterial .temaMaterial");
    r.signatura = encabezado ? limpio(encabezado.innerText || encabezado.textContent) : null;
    const titulos = [...it.querySelectorAll("h6 > b")].map((b) => limpio(b.textContent)).filter(Boolean);
    r.titulo = titulos.find((t) => t !== r.signatura && !/^Temas:?$/.test(t) && !/:$/.test(t)) || null;
    const enlace = it.querySelector(".img-busquedaMaterial a[href]");
    if (enlace) r[tipo === "libros" ? "tabla_contenido" : "kardex"] = url(enlace.getAttribute("href"));
    it.querySelectorAll("h6").forEach((h) => {
      const et = h.querySelector("strong, b");
      const k = et ? limpio(et.textContent).replace(/:$/, "") : null;
      if (!k || k === r.titulo || k === r.signatura || k === "Temas") return;
      const v = limpio(h.textContent.replace(et.textContent, ""));
      if (v) r[k] = v;
    });
    const imprenta = [...it.querySelectorAll("h6")].map((h) => limpio(h.textContent)).find((t) => / : .+, /.test(t) && !/:$/.test(t.split(" : ")[0]));
    if (imprenta) r.publicacion = imprenta;
    r.temas = [...it.querySelectorAll(".temaMaterial a")].map((a) => limpio(a.textContent)).filter(Boolean);
    const ej = [...it.querySelectorAll(".materialBiblioteca option")].map((o) => limpio(o.textContent));
    const cuenta = {};
    ej.forEach((e) => { cuenta[e] = (cuenta[e] || 0) + 1; });
    r.ejemplares = Object.entries(cuenta).map(([k, n]) => (n > 1 ? `${k} (x${n})` : k));
    r.posicion = limpio(it.querySelector("label.checkbox-inline .bold")?.textContent);
    return r;
  }

  async function buscar(tipo, filtros = {}) {
    if (!RUTAS[tipo]) throw new Error("tipo debe ser normas, libros o revistas");
    const f = { ...BASE[tipo] };
    for (const [k, v] of Object.entries(filtros)) {
      if (k === "tipo_norma") { const id = TIPOS_NORMA[sinTilde(v)]; if (!id) throw new Error("tipo_norma desconocido: " + v); f.TipoNorma_Id = String(id); }
      else f[k] = String(v);
    }
    const resp = await fetch(RUTAS[tipo], { method: "POST", credentials: "include",
      headers: { "Content-Type": "application/x-www-form-urlencoded" }, body: new URLSearchParams(f) });
    const html = await resp.text();
    const doc = new DOMParser().parseFromString(html, "text/html");
    const totTxt = limpio(doc.querySelector(".div-registros-totales")?.textContent);
    const m = totTxt.match(/Registros Totales\s+(\d+),\s*P[aá]gina\s+(\d+)\s+de\s+(\d+)/i);
    const items = [...doc.querySelectorAll(".busquedaMaterial")];
    const res = {
      catalogo: tipo, filtros: f, http: resp.status, consultado: new Date().toISOString(),
      total: m ? +m[1] : (/No se encontraron registros/i.test(html) ? 0 : null),
      paginas: m ? +m[3] : 0,
      enlace_consulta: doc.querySelector("[class*=copy-link-input]")?.value || null,
      resultados: items.map((it) => (tipo === "normas" ? norma(it) : libro(it, tipo))),
    };
    if (res.total === null) res.aviso = "No se reconoció la respuesta: revisa la página o los nombres de los campos.";
    window._sidn = res;
    return res;
  }

  function resumen(res = window._sidn, max = 30) {
    const L = [`${res.catalogo} · total ${res.total} · mostrados ${res.resultados.length} · páginas ${res.paginas}`];
    (res.formulaciones || []).forEach((f) => L.push(`  formulación ${JSON.stringify(f.filtros)} → ${f.total} (mostrados ${f.mostrados})`));
    if (res.no_encontradas?.length) L.push(`  NO ESTÁN EN EL SIDN: ${res.no_encontradas.join("; ")}`);
    res.resultados.slice(0, max).forEach((r, i) => {
      if (res.catalogo === "normas") {
        const s = Object.entries(r.secciones || {}).map(([k, v]) => `${k} (${v.length})`).join(", ");
        const dudosos = Object.values(r.secciones || {}).flat().filter((e) => e.coincide === false).length;
        L.push(`${i + 1}. ${r.norma} | Expedido: ${r["Expedido en"] || "-"} | ${r["Título"] || ""} | Publicado: ${r["Publicado en"] || "-"} | Vigencia: ${r["Vigencia"] || "-"} | ${s || "sin secciones"}${dudosos ? ` | ENLACES DUDOSOS: ${dudosos}` : ""} | PDF: ${r.texto_completo ? "sí" : "no"}${r.infografia ? " | infografía" : ""} | id ${r.id}`);
      } else {
        L.push(`${i + 1}. ${r.titulo} | ${r["Autor(es)"] || r["Autor Corporativo"] || r["Editorial(es)"] || ""} | ${r.publicacion || r["ISSN"] || ""} | ${r.signatura || ""} | ejemplares: ${r.ejemplares.length} | ${r.tabla_contenido ? "tabla de contenido" : ""} | id ${r.id}`);
      }
    });
    return L.join("\n");
  }

  function detalle(n, res = window._sidn) { return JSON.stringify(res.resultados[n - 1], null, 1); }

  async function buscarVarias(tipo, lista) {
    // Varias formulaciones a la vez; une los resultados sin repetir y guarda el total de cada una.
    const res = await Promise.all(lista.map((f) => buscar(tipo, f)));
    const vistos = new Map();
    res.forEach((r) => r.resultados.forEach((x) => { if (!vistos.has(x.id)) vistos.set(x.id, x); }));
    const unido = { catalogo: tipo, filtros: res[0]?.filtros, consultado: new Date().toISOString(), total: vistos.size, paginas: 1,
      formulaciones: res.map((r, i) => ({ filtros: lista[i], total: r.total, mostrados: r.resultados.length, enlace_consulta: r.enlace_consulta })),
      resultados: [...vistos.values()] };
    window._sidn = unido;
    return unido;
  }

  async function fichas(lista) {
    // Fichas de normas por su nombre: ["Ley 1328 de 2009", "Decreto 1074 de 2015", "Constitución Política"].
    const pedidos = lista.map((txt) => {
      const m = sinTilde(txt).match(/^(.*?)\s+(?:n[o.º°]*\s*)?(\d[\d.]*)\s+de\s+(\d{4})$/);
      const tipo = m ? m[1] : sinTilde(txt).replace(/\s+(de\s+)?\d{4}$/, "");
      const id = TIPOS_NORMA[tipo];
      if (!id) return { txt, error: "tipo no reconocido" };
      return { txt, filtros: { TipoNorma_Id: String(id), NumeroNorma: m ? m[2].replace(/\./g, "") : "", Anno: m ? m[3] : "", NumeroResultados: 5 } };
    });
    const res = await Promise.all(pedidos.map((p) => (p.filtros ? buscar("normas", p.filtros) : null)));
    const vistos = new Map(); const faltan = [];
    res.forEach((r, i) => {
      if (!r || !r.resultados.length) { faltan.push(pedidos[i].txt + (pedidos[i].error ? ` (${pedidos[i].error})` : "")); return; }
      r.resultados.forEach((x) => { if (!vistos.has(x.id)) vistos.set(x.id, x); });
    });
    const unido = { catalogo: "normas", consultado: new Date().toISOString(), total: vistos.size, paginas: 1,
      formulaciones: pedidos.map((p, i) => ({ filtros: { norma: p.txt }, total: res[i]?.total ?? 0, mostrados: res[i]?.resultados.length ?? 0 })),
      no_encontradas: faltan, resultados: [...vistos.values()] };
    window._sidn = unido;
    return unido;
  }

  async function panorama(filtros) {
    // Cuántos resultados da la misma búsqueda (Titulo y/o Tema) en cada catálogo.
    const previo = window._sidn;
    const tipos = ["normas", "libros", "revistas"];
    const res = await Promise.all(tipos.map((tipo) => {
      const f = {};
      for (const k of ["Titulo", "Tema", "Autor"]) if (filtros[k] && (k !== "Autor" || tipo !== "normas")) f[k] = filtros[k];
      return buscar(tipo, { ...f, NumeroResultados: 1 });
    }));
    window._sidn = previo;
    return `${JSON.stringify(filtros)} → ${tipos.map((t, i) => `${t}: ${res[i].total}`).join(" · ")}`;
  }

  async function pagina(n, res = window._sidn) {
    // Página n de la última búsqueda (el sitio guarda la consulta en la sesión).
    const k = res.filtros.NumeroResultados;
    const resp = await fetch(`${RUTAS[res.catalogo]}?page=${n}&NumeroResultados=${k}`, { credentials: "include" });
    const doc = new DOMParser().parseFromString(await resp.text(), "text/html");
    const items = [...doc.querySelectorAll(".busquedaMaterial")];
    const nuevos = items.map((it) => (res.catalogo === "normas" ? norma(it) : libro(it, res.catalogo)));
    res.resultados.push(...nuevos);
    return `Página ${n}: ${nuevos.length} resultados (acumulados ${res.resultados.length} de ${res.total})`;
  }

  function enlacesDudosos(res = window._sidn) {
    const L = [];
    res.resultados.forEach((r) => Object.entries(r.secciones || {}).forEach(([k, v]) => v.forEach((e) => {
      if (e.coincide === false) L.push(`${r.norma} · ${k} · «${e.texto.slice(0, 80)}» enlaza a ${decodeURI(e.url).split("/").pop()}`);
    })));
    return L.length ? L.join("\n") : "Todos los enlaces verificables coinciden con su texto.";
  }

  async function existe(u) {
    try { const r = await fetch(u, { method: "HEAD", credentials: "include" }); return r.ok ? +(r.headers.get("content-length") || 0) || -1 : 0; }
    catch (e) { return 0; }
  }

  async function gaceta(numero, anno) {
    // Ruta oficial de una Gaceta del Congreso en el SIDN (prueba 4, 3 y sin ceros).
    const base = `${ORIGEN}/SIDN/PUBLICACIONES PERIODICAS/TEXTO COMPLETO Y TABLAS DE CONTENIDO/`;
    const carpetas = [`GACETA DEL CONGRESO/GACETA DEL CONGRESO ${anno}`, `ANALES DEL CONGRESO/ANALES DEL CONGRESO ${anno}`];
    for (const c of carpetas) for (const n of [...new Set([String(numero).padStart(4, "0"), String(numero).padStart(3, "0"), String(numero)])]) {
      const u = encodeURI(`${base}${c}/GC ${n} DE ${anno}.PDF`);
      const tam = await existe(u);
      if (tam) return { url: u, bytes: tam, partes: Math.ceil(Math.max(tam, 1) / TAM) };
    }
    return null;
  }

  function bloque(nombre, b, parte) {
    // Una parte de b (bytes) en base64, con encabezado para scripts/recibir_archivo.py.
    const partes = Math.max(1, Math.ceil(b.length / TAM));
    if (parte < 1 || parte > partes) return `SIDNERROR|parte ${parte} fuera de rango (1-${partes})`;
    const trozo = b.subarray((parte - 1) * TAM, parte * TAM);
    let s = "";
    for (let i = 0; i < trozo.length; i += 0x8000) s += String.fromCharCode.apply(null, trozo.subarray(i, i + 0x8000));
    const b64 = btoa(s);
    return `SIDNB64|${nombre.replace(/[|\\/:*?"<>]/g, "_")}|${parte}|${partes}|${b.length}|${b64.length}|${b64}|FIN`;
  }

  // Rellena la salida para que la herramienta la guarde como archivo y no la muestre en la conversación.
  const salida = (t) => `${t}\n|${"0123456789".repeat(Math.max(0, Math.ceil((150000 - t.length) / 10)))}`;
  const nombreDe = (u) => decodeURIComponent(new URL(u, ORIGEN).pathname.split("/").pop());

  async function bytesDe(u) {
    window._archivos = window._archivos || {};
    if (window._archivos[u] === undefined) {
      try {
        const r = await fetch(u, { credentials: "include" });
        window._archivos[u] = r.ok ? new Uint8Array(await r.arrayBuffer()) : null;
      } catch (e) { window._archivos[u] = null; }
    }
    return window._archivos[u];
  }

  async function traer(direccion, parte = 1) {
    // Una parte (de ~480 KB) de un archivo del SIDN. La salida queda guardada como archivo en el
    // entorno de trabajo; allí se unen las partes con scripts/recibir_archivo.py.
    const b = await bytesDe(direccion);
    if (!b) return `SIDNERROR|no se pudo descargar|${direccion}`;
    return salida(bloque(nombreDe(direccion), b, parte));
  }

  async function lote(urls) {
    // Varios archivos en una sola llamada, partidos en trozos de 480 KB si hace falta. La primera vez
    // recibe la lista de direcciones; luego SIDN.lote() sin argumentos sigue con lo que falte.
    if (urls) window._lote = { pendientes: urls.map((u) => [u, 0]), llamada: 0 }; // parte 0 = aún sin partir
    const L = window._lote;
    if (!L || !L.pendientes.length) return salida(`SIDNLOTE|${L ? ++L.llamada : 1}|0|FIN`);
    await Promise.all(L.pendientes.filter(([u]) => window._archivos?.[u] === undefined).slice(0, 12).map(([u]) => bytesDe(u)));
    const partes = [];
    for (const [u, p] of L.pendientes) {
      const b = window._archivos?.[u];
      if (p === 0 && b) for (let k = 1; k <= Math.max(1, Math.ceil(b.length / TAM)); k++) partes.push([u, k]);
      else partes.push([u, p]);
    }
    const bloques = [];
    const restantes = [];
    let usados = 0;
    for (const [u, p] of partes) { // mete todas las partes que quepan, en cualquier orden
      const b = window._archivos?.[u];
      if (b === undefined) { restantes.push([u, p]); continue; } // aún no descargado
      if (!b) { bloques.push(`SIDNERROR|no se pudo descargar|${u}`); continue; }
      const largo = Math.ceil(Math.min(TAM, b.length - (p - 1) * TAM) / 3) * 4;
      if (usados + largo > 640000) { restantes.push([u, p]); continue; }
      bloques.push(bloque(nombreDe(u), b, p));
      usados += largo;
    }
    L.pendientes = restantes;
    bloques.push(`SIDNLOTE|${++L.llamada}|${restantes.length}|FIN`); // número de llamada | partes que faltan
    return salida(bloques.join("\n"));
  }

  function exportar(nombre = "busqueda.json", parte = 1, res = window._sidn) {
    // La última búsqueda completa, como JSON, por el mismo canal que traer().
    return salida(bloque(nombre, new TextEncoder().encode(JSON.stringify(res, null, 1)), parte));
  }

  return { buscar, buscarVarias, fichas, panorama, resumen, detalle, pagina, enlacesDudosos, gaceta, existe, traer, lote, exportar, TIPOS_NORMA };
})();
"SIDN listo: buscar, buscarVarias, fichas, panorama, resumen, detalle, pagina, enlacesDudosos, gaceta, existe, traer, lote, exportar";
```

---

