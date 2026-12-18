# Anexo L · Script `scripts/buscar_indices.py`

Escríbelo tal cual (Write) antes del Paso 3. Usa `pdftotext`; si un índice es una imagen sin texto, lo lee con `tesseract` (idioma `spa`).

```python
#!/usr/bin/env python3
"""Busca un tema dentro de los índices (tablas de contenido) de los libros del SIDN.

Uso:
    python3 buscar_indices.py <carpeta_o_pdfs...> --terminos "información" "publicidad engañosa"
                              [--libros datos/libros.json] [--salida indices.json] [--max 6]

Para cada índice extrae el texto (pdftotext -layout; si el PDF no tiene texto y hay tesseract,
lo lee con OCR), arma cada entrada con su página y la parte o capítulo al que pertenece, y
devuelve las entradas que contienen los términos. Un término coincide si todas sus palabras
significativas aparecen en la entrada (sin distinguir tildes, mayúsculas ni plurales simples).
Con --libros (el JSON que deja SIDN.exportar) agrega título, autor y signatura de cada obra.
El resultado (--salida) lo usa prellenar_entrega.py.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path
from urllib.parse import unquote

VACIAS = {"de", "del", "la", "las", "el", "los", "y", "en", "por", "para", "con", "a", "al", "o", "u", "su", "sus",
          "un", "una", "que", "se", "lo", "e", "frente", "sobre", "entre"}
PAGINA = re.compile(r"(?:\.{2,}|\s{2,}|…+)\s*([0-9]{1,4}|[ivxlc]{1,7})\s*$", re.I)
ENCABEZADO = re.compile(r"^\s*(cap[ií]tulo|t[ií]tulo|parte|secci[oó]n|libro|eje\s+tem[aá]tico|primera|segunda|tercera|cuarta|quinta)\b", re.I)


def plano(t: str) -> str:
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = re.sub(r"\.{2,}|…", " ", t)
    return re.sub(r"[^a-z0-9ñ ]+", " ", t)


RUIDO = re.compile(r"^([ivxlc]+ |\d{1,3} )?(indice( general)?|contenido|tabla de contenido|pag|pags|pagina)?( [ivxlc]+| \d{1,3})?$")


def misma_palabra(w: str, f: str) -> bool:
    """Igual, en plural o con otro género; las palabras largas admiten cualquier terminación."""
    if f == w or f in (w + "s", w + "es") or w in (f + "s", f + "es"):
        return True
    if len(w) > 3 and w[-1] in "ao" and f[-1:] in "ao" and f[:-1] == w[:-1]:
        return True
    return len(w) >= 10 and f.startswith(w[:-1])


def coincide(termino: str, texto_plano: str) -> bool:
    palabras = [w for w in plano(termino).split() if w not in VACIAS and len(w) > 2]
    fichas = texto_plano.split()
    return bool(palabras) and all(any(misma_palabra(w, f) for f in fichas) for w in palabras)


def texto_pdf(ruta: Path) -> str:
    r = subprocess.run(["pdftotext", "-layout", str(ruta), "-"], capture_output=True, text=True)
    texto = r.stdout if r.returncode == 0 else ""
    if len(texto.split()) >= 30 or not (shutil.which("pdftoppm") and shutil.which("tesseract")):
        return texto
    with tempfile.TemporaryDirectory() as tmp:  # índice escaneado sin texto: OCR
        subprocess.run(["pdftoppm", "-r", "200", "-png", str(ruta), f"{tmp}/p"], capture_output=True)
        partes = []
        for img in sorted(Path(tmp).glob("p*.png")):
            o = subprocess.run(["tesseract", str(img), "-", "-l", "spa", "--psm", "6"], capture_output=True, text=True)
            partes.append(o.stdout)
        return "\n".join(partes)


def entradas(texto: str):
    """[(texto de la entrada, página, sección)]"""
    salida, buffer, seccion, ultimo_encabezado = [], [], "", 0
    lineas = [l.rstrip() for l in texto.splitlines()]
    for i, linea in enumerate(lineas):
        limpia = linea.strip()
        if not limpia or RUIDO.match(plano(limpia).strip()):
            continue  # vacías y encabezados de página del índice («XIV ÍNDICE GENERAL», «PÁG.»)
        if ENCABEZADO.match(limpia) and not PAGINA.search(limpia):
            siguiente = next((l.strip() for l in lineas[i + 1:i + 3] if l.strip()), "")
            seccion = limpia if PAGINA.search(siguiente) else f"{limpia} · {siguiente}"
            ultimo_encabezado = i + (0 if PAGINA.search(siguiente) else 1)
            buffer = []
            continue
        if i == ultimo_encabezado:
            continue
        m = PAGINA.search(limpia)
        buffer.append(PAGINA.sub("", limpia).strip() if m else limpia)
        if m:
            entrada = re.sub(r"\s{2,}", " ", " ".join(buffer)).strip(" .")
            # Une palabras partidas al final de línea: «de\u00ad recho», «co- lombiano».
            entrada = re.sub("\u00ad\\s*", "", entrada)
            entrada = re.sub(r"(?<=[a-záéíóúñ])- (?=[a-záéíóúñ])", "", entrada)
            entrada = re.sub(r"^(?:[ivxlc]+|\d{1,3})\s+(?:[ií]ndice general|contenido)\s+", "", entrada, flags=re.I)
            if entrada:
                salida.append((entrada, m.group(1), seccion))
            buffer = []
        elif len(buffer) > 4:  # líneas sin página (portadas, notas): se descartan
            buffer = buffer[-2:]
    return salida


def main() -> int:
    args = sys.argv[1:]
    def opcion(nombre, defecto=None, varios=False):
        if nombre not in args:
            return defecto
        i = args.index(nombre)
        valores = []
        for v in args[i + 1:]:
            if v.startswith("--"):
                break
            valores.append(v)
        del args[i:i + 1 + len(valores)]
        return valores if varios else (valores[0] if valores else defecto)
    terminos = opcion("--terminos", [], varios=True)
    libros_json = opcion("--libros")
    destino = opcion("--salida")
    maximo = int(opcion("--max", "6"))
    if not terminos or not args:
        print(__doc__)
        return 2

    fichas = {}
    if libros_json:
        datos = json.loads(Path(libros_json).read_text(encoding="utf-8"))
        for r in datos.get("resultados", []):
            if r.get("tabla_contenido"):
                fichas[unquote(r["tabla_contenido"]).split("/")[-1].lower()] = r

    pdfs = []
    for a in args:
        p = Path(a)
        pdfs += sorted(p.glob("*.pdf")) + sorted(p.glob("*.PDF")) if p.is_dir() else [p]

    resultado = {}
    for pdf in pdfs:
        texto = texto_pdf(pdf)
        ficha = fichas.get(pdf.name.lower(), {})
        hallazgos = []
        for entrada, pagina, seccion in entradas(texto):
            plano_entrada = plano(entrada)
            terms = [t for t in terminos if coincide(t, plano_entrada)]
            if not terms:
                continue
            hallazgos.append({"entrada": entrada[:200], "pagina": pagina, "seccion": seccion[:120], "terminos": terms})
        hallazgos.sort(key=lambda h: -len(h["terminos"]))
        clave = ficha.get("id") or pdf.name
        resultado[clave] = {
            "archivo": pdf.name, "titulo": ficha.get("titulo"), "autor": ficha.get("Autor(es)") or ficha.get("Autor Corporativo"),
            "signatura": ficha.get("signatura"), "palabras_indice": len(texto.split()),
            "coincidencias": hallazgos[:maximo], "total_coincidencias": len(hallazgos),
        }
        nombre = (ficha.get("titulo") or pdf.name)[:70]
        print(f"\n== {nombre}  ({len(hallazgos)} coincidencias{'; ÍNDICE SIN TEXTO' if len(texto.split()) < 30 else ''})")
        for h in hallazgos[:maximo]:
            print(f"   p. {h['pagina']:>5} · {h['entrada'][:110]}" + (f"   [{h['seccion'][:60]}]" if h["seccion"] else ""))
    if destino:
        Path(destino).write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"\nResultado en {destino}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

---

