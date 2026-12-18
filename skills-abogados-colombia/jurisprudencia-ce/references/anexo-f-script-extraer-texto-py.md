# Anexo F · Script `scripts/extraer_texto.py`

Escríbelo tal cual (Write) antes de extraer texto (modo A con descarga del buscador tradicional, o modo B). Saca el texto sin los números de las llamadas de nota y pone las notas al final, después de una línea «NOTAS AL PIE», que el Anexo E usa para separar las partes. Lee el HTML del buscador tradicional respetando su codificación (windows-1252): abrirlo como UTF-8 daña las tildes y el cotejo.

```python
#!/usr/bin/env python3
"""Extrae el texto de providencias del Consejo de Estado a archivos .txt.

Uso:
    python3 extraer_texto.py <archivo_o_carpeta> <carpeta_salida>

Lee .docx (el Word que baja el botón «Descargar» de SAMAI), .htm/.html (el
texto del buscador tradicional, en windows-1252: se respeta el charset que
declara el archivo), .pdf y .txt.
- Word y HTML: quita los números de las llamadas de nota y pone las notas al
  final, después de la línea «NOTAS AL PIE».
- PDF: usa pdftotext (poppler) si existe; si no, pypdf. Las llamadas de nota
  quedan pegadas al texto y las notas al pie de cada página. Si un PDF no
  tiene texto (escaneado), lo reporta para que se haga OCR antes del cotejo.
"""
import re
import shutil
import subprocess
import sys
import zipfile
from html import unescape
from pathlib import Path

MARCA_NOTAS = "NOTAS AL PIE"


def pdf(ruta: Path) -> str:
    if shutil.which("pdftotext"):
        r = subprocess.run(["pdftotext", "-layout", str(ruta), "-"],
                           capture_output=True, text=True)
        if r.returncode == 0:
            return r.stdout
    try:
        from pypdf import PdfReader
    except ImportError:
        raise SystemExit("Instala pypdf: pip install pypdf --break-system-packages")
    return "\n".join((p.extract_text() or "") for p in PdfReader(str(ruta)).pages)


def _xml_a_texto(xml: str) -> str:
    # quita códigos de campo y texto borrado con control de cambios
    xml = re.sub(r"(?s)<w:instrText\b[^>]*>.*?</w:instrText>", "", xml)
    xml = re.sub(r"(?s)<w:delText\b[^>]*>.*?</w:delText>", "", xml)
    xml = re.sub(r"<w:tab/>", "\t", xml)
    xml = re.sub(r"<w:(?:br|cr)\b[^>]*/>", "\n", xml)
    xml = re.sub(r"</w:p>", "\n", xml)
    # las llamadas de nota (<w:footnoteReference/>) no tienen texto: desaparecen aquí
    return unescape(re.sub(r"<[^>]+>", "", xml))


def docx(ruta: Path) -> str:
    with zipfile.ZipFile(ruta) as z:
        nombres = set(z.namelist())
        texto = _xml_a_texto(z.read("word/document.xml").decode("utf-8", errors="replace"))
        notas = []
        for parte, etiqueta in (("word/footnotes.xml", "footnote"), ("word/endnotes.xml", "endnote")):
            if parte not in nombres:
                continue
            xml = z.read(parte).decode("utf-8", errors="replace")
            for m in re.finditer(r"(?s)<w:" + etiqueta + r"\b([^>]*)>(.*?)</w:" + etiqueta + ">", xml):
                if re.search(r'w:type="(?:separator|continuationSeparator|continuationNotice)"', m.group(1)):
                    continue
                cuerpo = re.sub(r"\s+", " ", _xml_a_texto(m.group(2))).strip()
                if cuerpo:
                    notas.append(cuerpo)
    if notas:
        texto += "\n" + MARCA_NOTAS + "\n" + "\n".join(f"{i} {n}" for i, n in enumerate(notas, 1)) + "\n"
    return texto


def html(ruta: Path) -> str:
    crudo = ruta.read_bytes()
    m = re.search(rb"charset\s*=\s*[\"']?([A-Za-z0-9_-]+)", crudo[:5000])
    codif = m.group(1).decode("ascii") if m else "utf-8"
    try:
        t = crudo.decode(codif, errors="replace")
    except LookupError:
        t = crudo.decode("utf-8", errors="replace")
    t = re.sub(r"(?is)<(script|style)\b.*?</\1>", "", t)
    t = re.sub(r"(?s)<!--.*?-->", "", t)
    # llamadas de nota: OpenOffice (class="sdfootnoteanc") y Word (href="#_ftn1")
    t = re.sub(r'(?is)<a\b[^>]*(?:class="?sdfootnoteanc|href="#_ftn\d)[^>]*>.*?</a>', "", t)
    # las notas empiezan en el primer <div id="sdfootnote1"> o <div id="ftn1">
    t = re.sub(r'(?i)(<div\b[^>]*id="?(?:sdfootnote|ftn)1"?[^>]*>)', "<p>" + MARCA_NOTAS + r"</p>\1", t, count=1)
    # en HTML un salto de línea del código es un espacio (Word corta los párrafos así)
    t = re.sub(r"\s*\r?\n\s*", " ", t)
    t = re.sub(r"(?i)<br\s*/?>", "\n", t)
    t = re.sub(r"(?i)</(p|div|h[1-6]|li|tr|table)>", "\n", t)
    t = re.sub(r"(?i)</t[dh]>", "\t", t)
    t = unescape(re.sub(r"<[^>]+>", "", t))
    t = t.replace(chr(0x00A0), " ")
    t = re.sub(r"[ \t]+\n", "\n", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip() + "\n"


LECTORES = {".pdf": pdf, ".docx": docx, ".html": html, ".htm": html,
            ".txt": lambda r: r.read_text(encoding="utf-8", errors="replace")}


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    entrada, salida = Path(sys.argv[1]), Path(sys.argv[2])
    salida.mkdir(parents=True, exist_ok=True)
    archivos = [entrada] if entrada.is_file() else sorted(entrada.iterdir())
    for a in archivos:
        lector = LECTORES.get(a.suffix.lower())
        if not lector:
            continue
        texto = lector(a)
        destino = salida / (a.stem + ".txt")
        destino.write_text(texto, encoding="utf-8")
        palabras = len(texto.split())
        aviso = "  <- sin texto: requiere OCR" if palabras < 50 else ""
        notas = "  (con notas al pie)" if re.search(r"^\s*" + MARCA_NOTAS + r"\s*$", texto, re.M) else ""
        print(f"{a.name} -> {destino} ({palabras} palabras){notas}{aviso}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```
