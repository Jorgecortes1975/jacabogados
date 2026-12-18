# Anexo F · Script `scripts/extraer_texto.py`

Escríbelo tal cual (Write) antes de extraer texto (modo A con descarga, o modo B). Lee el .htm de la relatoría respetando su codificación (windows-1252); abrirlo como UTF-8 daña las tildes y el cotejo.

```python
#!/usr/bin/env python3
"""Extrae el texto de providencias de la Corte Constitucional a archivos .txt.

Uso:
    python3 extraer_texto.py <archivo_o_carpeta> <carpeta_salida>

Lee .htm/.html (el texto de la relatoría viene en windows-1252: se respeta el
charset que declara el archivo), .pdf, .docx y .txt.
PDF: usa pdftotext (poppler) si existe; si no, pypdf. Si un PDF no tiene texto
(escaneado), lo reporta para que se haga OCR antes del cotejo.
"""
import re
import shutil
import subprocess
import sys
import zipfile
from html import unescape
from pathlib import Path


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


def docx(ruta: Path) -> str:
    with zipfile.ZipFile(ruta) as z:
        xml = z.read("word/document.xml").decode("utf-8", errors="replace")
    xml = re.sub(r"</w:p>", "\n", xml)
    return unescape(re.sub(r"<[^>]+>", "", xml))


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
        print(f"{a.name} -> {destino} ({palabras} palabras){aviso}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```
