# Anexo J · Cotejo en la página de Ojeador

Para cuando el entorno de trabajo no puede descargar Ojeador y no hay textos en `providencias/`. Ejecútalo con la herramienta de JavaScript del navegador en la página `/caso/<providencia>` ya cargada (o en la consola). Usa la misma normalización del Anexo E. Si guardaste `window._t` al leer por tramos, se usa ese texto; si no, el de la página.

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
const texto = norm(window._t || document.body.innerText).toLowerCase();
const citas = [
  "Pega aquí la cita 1 tal como va en citas.json",
  "Pega aquí la cita 2",
];
citas.map((c, i) => `[${i + 1}] ${texto.includes(norm(c).toLowerCase()) ? "EXACTA" : "NO ENCONTRADA"}`).join("\n");
```

- **EXACTA** → pasa; registra en `citas.json` el resultado «EXACTA (cotejo en la página oficial)».
- **NO ENCONTRADA** → ubica el pasaje con una frase corta (`texto.indexOf(norm("frase corta").toLowerCase())`), lee ese tramo, copia el original y vuelve a cotejar. Si no aparece, retira la cita.

**Apoyos de las afirmaciones** (Paso 4, «Afirmaciones»): pégalos en la misma lista. Como la página trae el encabezado de Ojeador y la ficha técnica, mira además dónde cae cada apoyo EXACTA. Con `texto` ya calculado, ejecuta:

```javascript
const ini = texto.search(/magistrad[oa] ponente/);
const fin = Math.min(...["votos separados", "ficha técnica"].map((t) => texto.lastIndexOf(t)).filter((p) => p > 0), texto.length);
const donde = (a) => { const p = texto.indexOf(norm(a).toLowerCase()); return p < 0 ? "NO ENCONTRADA" : p > ini && p < fin ? "en la providencia" : "FUERA de la providencia (encabezado, votos separados o ficha técnica)"; };
citas.map((c, i) => `[${i + 1}] ${donde(c)}`).join("\n");
```

Solo cuenta «en la providencia». Para los apoyos de una página de resultados (temas y decisión de las tarjetas), ejecuta el primer bloque en esa página: ahí basta con EXACTA.

---

Autor: Juan David Vergara Melo · @vergarameloabogado · versión 1.6 (25 nov 2026)