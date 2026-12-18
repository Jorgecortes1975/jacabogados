# Anexo F · Script `scripts/extraer_texto.py`

Escríbelo tal cual (Write) antes del Paso 3. Usa `pdftotext` y `pdfinfo` (poppler); para el texto cifrado del Diario Oficial necesita `pdfminer.six` (`pip install pdfminer.six --break-system-packages`); para `--ocr`, `pdftoppm` y `tesseract` con el idioma `spa`; para .doc/.rtf, LibreOffice (`soffice`).

```python
#!/usr/bin/env python3
"""Extrae a .txt el texto de normas, gacetas y providencias del SIDN (PDF, DOC/RTF, DOCX, HTML, TXT).

Uso:
    python3 extraer_texto.py <archivo_o_carpeta> <carpeta_salida> [--paginas 14-19] [--ocr]

- PDF: una marca [[página N]] antes de cada página, para citar con localizador.
  Usa pdftotext (poppler). Si el texto sale cifrado (pasa en el Diario Oficial: «YHUD]» en vez
  de «veraz»), lo vuelve a extraer con pdfminer.six y traduce los glifos sin mapa de caracteres
  según el orden de glifos de las fuentes de Windows (Times New Roman, Arial). Informa cuántos
  glifos reparó y si quedaron dudosos.
- Páginas sin texto o con tramos ilegibles (fuentes recodificadas que salen como «,+!(3"»): con
  --ocr se leen además con tesseract (español, 300 ppp) y ese texto se guarda aparte en
  <nombre>_ocr.txt; cotejar_citas.py busca primero en el texto original y luego en el OCR.
  Sin --ocr, el script solo las informa.
- DOC/RTF (las «RTF» de jurisprudencia del SIDN suelen ser .doc de Word) y DOCX: LibreOffice
  (soffice) o, para .docx, lectura directa del XML.
"""
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from html import unescape
from pathlib import Path

# Orden de glifos de Times New Roman / Arial de Windows (orden Mac estándar sin «nonbreakingspace»
# ni «apple»), como puntos de código Unicode. 0 = sin equivalente. Verificado en el Diario Oficial.
GLIFOS_WINDOWS = [
    0, 0, 0, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44,
    45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60,
    61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76,
    77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92,
    93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108,
    109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124,
    125, 126, 196, 197, 199, 201, 209, 214, 220, 225, 224, 226, 228, 227, 229, 231,
    233, 232, 234, 235, 237, 236, 238, 239, 241, 243, 242, 244, 246, 245, 250, 249,
    251, 252, 8224, 176, 162, 163, 167, 8226, 182, 223, 174, 169, 8482, 180, 168, 8800,
    198, 216, 8734, 177, 8804, 8805, 165, 181, 8706, 8721, 8719, 960, 8747, 170, 186, 8486,
    230, 248, 191, 161, 172, 8730, 402, 8776, 8710, 171, 187, 8230, 192, 195, 213, 338,
    339, 8211, 8212, 8220, 8221, 8216, 8217, 247, 9674, 255, 376, 8260, 164, 8249, 8250, 64257,
    64258, 8225, 183, 8218, 8222, 8240, 194, 202, 193, 203, 200, 205, 206, 207, 204, 211,
    212, 210, 218, 219, 217, 305, 710, 732, 175, 728, 729, 730, 184, 733, 731, 711,
    321, 322, 352, 353, 381, 382, 166, 208, 240, 221, 253, 222, 254, 8722, 215, 185,
    178, 179, 189, 188, 190, 8355, 286, 287, 304, 350, 351, 262, 263, 268, 269, 273,
]
FUENTES_WINDOWS = re.compile(r"Times|Arial|Garamond|Verdana|Tahoma|Calibri|Cambria|Georgia|Bookman", re.I)
CONTROL = re.compile(r"[\x00-\x08\x0b\x0e-\x1f]")
OCR = False
LIGADURAS = {chr(0xFB01): "fi", chr(0xFB02): "fl", chr(0xFB00): "ff"}


BASURA = re.compile(r"[!\"#$%&'()*+,/]{3,}|" + chr(0xFFFD))


def ilegible(pagina: str) -> bool:
    return len(pagina.split()) < 15 or len(BASURA.findall(pagina)) >= 3


def ocr_pagina(ruta, n):
    if not (shutil.which("pdftoppm") and shutil.which("tesseract")):
        raise SystemExit("Falta pdftoppm o tesseract para el OCR")
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-r", "300", "-f", str(n), "-l", str(n), "-png", str(ruta), f"{tmp}/p"],
                       capture_output=True, check=True)
        img = next(Path(tmp).glob("p*.png"))
        r = subprocess.run(["tesseract", str(img), "-", "-l", "spa"], capture_output=True, text=True)
        return r.stdout


def rango(texto):
    if not texto:
        return None
    a, _, b = texto.partition("-")
    return int(a), int(b or a)


def paginas_pdftotext(ruta, ini, fin):
    paginas = []
    for p in range(ini, fin + 1):
        r = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), str(ruta), "-"],
                           capture_output=True, text=True)
        paginas.append(r.stdout if r.returncode == 0 else "")
    return paginas


def paginas_pdfminer(ruta, ini, fin):
    try:
        from pdfminer.high_level import extract_pages
        from pdfminer.layout import LTAnno, LTChar, LTTextContainer
    except ImportError:
        raise SystemExit("Instala pdfminer.six: pip install pdfminer.six --break-system-packages")
    reparados, dudosos = 0, 0
    paginas = []
    for pagina in extract_pages(str(ruta), page_numbers=list(range(ini - 1, fin))):
        trozos = []
        for caja in pagina:
            if not isinstance(caja, LTTextContainer):
                continue
            for linea in caja:
                for c in getattr(linea, "_objs", [linea]):
                    t = c.get_text() if isinstance(c, (LTChar, LTAnno)) else ""
                    m = re.fullmatch(r"\(cid:(\d+)\)", t)
                    if m and isinstance(c, LTChar):
                        n = int(m.group(1))
                        cp = GLIFOS_WINDOWS[n] if n < len(GLIFOS_WINDOWS) else 0
                        if cp and FUENTES_WINDOWS.search(c.fontname or ""):
                            t, reparados = chr(cp), reparados + 1
                        elif cp:
                            t, dudosos = chr(cp), dudosos + 1
                        else:
                            t, dudosos = chr(0xFFFD), dudosos + 1
                    trozos.append(t)
            trozos.append("\n")
        paginas.append("".join(trozos))
    return paginas, reparados, dudosos


def pdf(ruta, pags):
    info = subprocess.run(["pdfinfo", str(ruta)], capture_output=True, text=True).stdout
    total = int(re.search(r"Pages:\s+(\d+)", info).group(1)) if "Pages:" in info else 1
    ini, fin = pags or (1, total)
    fin = min(fin, total)
    paginas = paginas_pdftotext(ruta, ini, fin)
    unido = "".join(paginas)
    notas = []
    if len(CONTROL.findall(unido)) > max(5, len(unido) // 500):
        paginas, rep, dud = paginas_pdfminer(ruta, ini, fin)
        notas.append(f"texto cifrado reparado con pdfminer: {rep} glifos" + (f", {dud} DUDOSOS (revisa a ojo)" if dud else ""))
    malas = [ini + i for i, p in enumerate(paginas) if ilegible(p)]
    ocr = None
    if malas and OCR:
        ocr = "".join(f"\n[[página {n}]]\n{ocr_pagina(ruta, n)}" for n in malas)
        notas.append(f"OCR aparte de las páginas {malas} (coteja a ojo lo que cites de ellas)")
    elif malas:
        notas.append(f"páginas sin texto o con tramos ilegibles: {malas} (vuelve a extraer con --ocr)")
    if total and ini == 1 and fin == total:
        notas.append(f"{total} páginas")
    else:
        notas.append(f"páginas {ini}-{fin} de {total}")
    cuerpo = "".join(f"\n[[página {ini + i}]]\n{p}" for i, p in enumerate(paginas))
    return cuerpo, notas, ocr


def con_soffice(ruta):
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        raise SystemExit("Falta LibreOffice (soffice) para leer .doc/.rtf")
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([soffice, "--headless", "--convert-to", "txt:Text (encoded):UTF8", "--outdir", tmp, str(ruta)],
                       capture_output=True, text=True, timeout=180)
        salida = list(Path(tmp).glob("*.txt"))
        return (salida[0].read_text(encoding="utf-8", errors="replace") if salida else ""), ["convertido con LibreOffice"]


def docx(ruta, _):
    try:
        with zipfile.ZipFile(ruta) as z:
            xml = z.read("word/document.xml").decode("utf-8", errors="replace")
    except (zipfile.BadZipFile, KeyError):
        return con_soffice(ruta)
    xml = re.sub(r"</w:p>", "\n", xml)
    return unescape(re.sub(r"<[^>]+>", "", xml)), []


def html(ruta, _):
    t = ruta.read_text(encoding="utf-8", errors="replace")
    t = re.sub(r"(?is)<(script|style).*?</\1>", "", t)
    t = re.sub(r"(?i)<br\s*/?>|</p>|</h\d>|</li>|</div>", "\n", t)
    return unescape(re.sub(r"<[^>]+>", "", t)), []


def doc_o_rtf(ruta, _):
    return con_soffice(ruta)


LECTORES = {".pdf": pdf, ".docx": docx, ".doc": doc_o_rtf, ".rtf": doc_o_rtf, ".html": html, ".htm": html,
            ".txt": lambda r, _: (r.read_text(encoding="utf-8", errors="replace"), [])}


def main() -> int:
    global OCR
    args = sys.argv[1:]
    OCR = "--ocr" in args
    args = [a for a in args if a != "--ocr"]
    pags = None
    if "--paginas" in args:
        i = args.index("--paginas")
        pags = rango(args[i + 1])
        del args[i:i + 2]
    if len(args) != 2:
        print(__doc__)
        return 2
    entrada, salida = Path(args[0]), Path(args[1])
    salida.mkdir(parents=True, exist_ok=True)
    archivos = [entrada] if entrada.is_file() else sorted(p for p in entrada.iterdir() if p.is_file())
    for a in archivos:
        lector = LECTORES.get(a.suffix.lower())
        if not lector:
            continue
        texto, notas, *resto = lector(a, pags)
        ocr = resto[0] if resto else None

        def limpiar(t):
            for k, v in LIGADURAS.items():
                t = t.replace(k, v)
            return t.replace(chr(0xFEFF), "")  # BOM que deja LibreOffice

        texto = limpiar(texto)
        nombre = re.sub(r"[^\w.-]+", "_", a.stem).strip("_") + (f"_p{pags[0]}-{pags[1]}" if pags else "")
        destino = salida / (nombre + ".txt")
        destino.write_text(texto, encoding="utf-8")
        if ocr:
            (salida / (nombre + "_ocr.txt")).write_text(limpiar(ocr), encoding="utf-8")
        palabras = len(texto.split())
        aviso = "  <- SIN TEXTO: requiere OCR" if palabras < 50 else ""
        print(f"{a.name} -> {destino} ({palabras} palabras; {'; '.join(notas) or 'sin novedades'}){aviso}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

---

