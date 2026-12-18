# Anexo E · Script `scripts/cotejar_citas.py`

Escríbelo tal cual (Write) antes del Paso 4.

```python
#!/usr/bin/env python3
"""Cotejo de citas textuales contra el texto de normas, gacetas y providencias.

Uso:
    python3 cotejar_citas.py citas.json carpeta_textos/

citas.json: lista de objetos con "id", "fuente", "archivo" (nombre del .txt dentro de la
carpeta) y "cita". Ver Anexo G.

Resultado por cita:
    EXACTA         la cita aparece tal cual (normalizando espacios, comillas, guiones,
                   ligaduras y cortes de línea). Indica la página del PDF.
    EXACTA EN OCR  solo aparece en el texto OCR (<archivo>_ocr.txt): confírmala a ojo.
    CASI           hay un pasaje muy parecido (>= 85 %): se muestra el original para
                   reemplazar la cita.
    NO ENCONTRADA  no hay un pasaje parecido: la cita no se usa.
Código de salida 0 si todas son EXACTA; 1 en otro caso.
"""
import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

UMBRAL_CASI = 0.85
MARCA_PAGINA = re.compile(r"\[\[página (\d+)\]\]")

REEMPLAZOS = {
    "“": '"', "”": '"', "«": '"', "»": '"', "„": '"',
    "‘": "'", "’": "'", "–": "-", "—": "-",
    chr(0x00A0): " ",   # espacio duro
    chr(0x00AD): "",    # guion suave
    chr(0xFB01): "fi", chr(0xFB02): "fl", chr(0xFB00): "ff",
}
# Los caracteres invisibles se generan con chr() a propósito: escritos
# literalmente o como secuencias de escape, el guardado de la skill los borra.
ANCHO_CERO = "[" + "".join(chr(c) for c in (0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF)) + "]"


def normalizar(texto: str) -> str:
    texto = unicodedata.normalize("NFC", texto)
    for a, b in REEMPLAZOS.items():
        texto = texto.replace(a, b)
    texto = re.sub(ANCHO_CERO, "", texto)
    # palabras partidas al final de línea: "provi-\ndencia" -> "providencia"
    texto = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", texto)
    texto = re.sub(r"\s+", " ", texto)
    return texto.strip().strip('"').strip()


def paginas(texto: str):
    """[(número de página o None, texto normalizado)]"""
    partes = MARCA_PAGINA.split(texto)
    if len(partes) == 1:
        return [(None, normalizar(texto))]
    salida = [(None, normalizar(partes[0]))] if partes[0].strip() else []
    for i in range(1, len(partes), 2):
        salida.append((int(partes[i]), normalizar(partes[i + 1])))
    return salida


def ubicar(cita: str, pags) -> str:
    inicio = " ".join(cita.lower().split(" ")[:8])
    fin = " ".join(cita.lower().split(" ")[-8:])
    p1 = next((n for n, t in pags if n and inicio in t.lower()), None)
    p2 = next((n for n, t in pags if n and fin in t.lower()), None)
    if p1 and p2 and p1 != p2:
        return f" · págs. {p1}-{p2} del PDF"
    return f" · pág. {p1 or p2} del PDF" if (p1 or p2) else ""


def mejor_pasaje(cita: str, texto: str):
    """Busca la ventana del texto más parecida a la cita."""
    palabras_t = texto.split(" ")
    n = len(cita.split(" "))
    if not palabras_t or n == 0:
        return 0.0, ""
    ancla = difflib.SequenceMatcher(None, autojunk=False)
    ancla.set_seq2(cita.lower())
    mejor = (0.0, "")
    paso = max(1, n // 4)
    for tam in {max(1, n - 2), n, n + 2}:
        for i in range(0, max(1, len(palabras_t) - tam + 1), paso):
            ventana = " ".join(palabras_t[i:i + tam])
            ancla.set_seq1(ventana.lower())
            if ancla.real_quick_ratio() < mejor[0] or ancla.quick_ratio() < mejor[0]:
                continue
            r = ancla.ratio()
            if r > mejor[0]:
                mejor = (r, ventana)
    if mejor[1]:  # refinar alrededor del mejor resultado palabra a palabra
        inicio = texto.find(mejor[1])
        if inicio >= 0:
            idx = len(texto[:inicio].split(" ")) - 1
            for tam in range(max(1, n - 3), n + 4):
                for i in range(max(0, idx - paso), min(len(palabras_t), idx + paso + 1)):
                    ventana = " ".join(palabras_t[i:i + tam])
                    ancla.set_seq1(ventana.lower())
                    r = ancla.ratio()
                    if r > mejor[0]:
                        mejor = (r, ventana)
    return mejor


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    citas = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    carpeta = Path(sys.argv[2])
    todas_exactas = True
    print(f"COTEJO DE CITAS · {len(citas)} citas")
    print("=" * 72)
    for c in citas:
        cid = c.get("id", "?")
        fuente = c.get("fuente", c.get("providencia", "?"))
        archivo = carpeta / c.get("archivo", "")
        cita = normalizar(c.get("cita", ""))
        if not archivo.is_file():
            print(f"[{cid}] {fuente}: SIN ARCHIVO ({archivo})")
            todas_exactas = False
            continue
        crudo = archivo.read_text(encoding="utf-8", errors="replace")
        pags = paginas(crudo)
        texto = " ".join(t for _, t in pags)
        if not cita:
            print(f"[{cid}] {fuente}: CITA VACÍA")
            todas_exactas = False
            continue
        if cita.lower() in texto.lower():
            print(f"[{cid}] {fuente}: EXACTA{ubicar(cita, pags)}")
            continue
        # Respaldo: texto OCR de las páginas ilegibles (extraer_texto.py --ocr)
        archivo_ocr = archivo.with_name(archivo.stem + "_ocr.txt")
        if archivo_ocr.is_file():
            pags_ocr = paginas(archivo_ocr.read_text(encoding="utf-8", errors="replace"))
            texto_ocr = " ".join(t for _, t in pags_ocr)
            if cita.lower() in texto_ocr.lower():
                print(f"[{cid}] {fuente}: EXACTA EN OCR{ubicar(cita, pags_ocr)}. Confírmala a ojo en la imagen de la página.")
                continue
            texto = texto + " " + texto_ocr
            pags = pags + pags_ocr
        todas_exactas = False
        ratio, pasaje = mejor_pasaje(cita, texto)
        if ratio >= UMBRAL_CASI:
            print(f"[{cid}] {fuente}: CASI ({ratio:.0%}){ubicar(pasaje, pags)}. Reemplaza la cita por el original:")
            print(f'      "{pasaje}"')
        else:
            print(f"[{cid}] {fuente}: NO ENCONTRADA (mejor parecido {ratio:.0%}). No usar esta cita.")
    print("=" * 72)
    print("Todas exactas." if todas_exactas else "Hay citas por corregir o retirar.")
    return 0 if todas_exactas else 1


if __name__ == "__main__":
    sys.exit(main())
```

---

