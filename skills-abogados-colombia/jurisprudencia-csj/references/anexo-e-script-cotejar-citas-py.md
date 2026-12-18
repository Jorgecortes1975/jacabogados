# Anexo E · Script `scripts/cotejar_citas.py`

Escríbelo tal cual (Write) antes del Paso 4.

```python
#!/usr/bin/env python3
"""Cotejo de citas textuales contra el texto de las providencias.

Uso:
    python3 cotejar_citas.py citas.json carpeta_providencias/

citas.json: lista de objetos con "id", "providencia", "archivo" (nombre del
.txt dentro de la carpeta) y "cita". Ver Anexo G.

Resultado por cita:
    EXACTA         la cita aparece tal cual (normalizando espacios, comillas,
                   guiones y cortes de línea).
    CASI           hay un pasaje muy parecido (>= 85 %): se muestra el texto
                   original para reemplazar la cita.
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

REEMPLAZOS = {
    "“": '"', "”": '"', "«": '"', "»": '"', "„": '"',
    "‘": "'", "’": "'", "–": "-", "—": "-",
    chr(0x00A0): " ",  # espacio duro
    chr(0x00AD): "",   # guion suave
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
    # refinar alrededor del mejor resultado palabra a palabra
    if mejor[1]:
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
        prov = c.get("providencia", "?")
        archivo = carpeta / c.get("archivo", "")
        cita = normalizar(c.get("cita", ""))
        if not archivo.is_file():
            print(f"[{cid}] {prov}: SIN ARCHIVO ({archivo})")
            todas_exactas = False
            continue
        texto = normalizar(archivo.read_text(encoding="utf-8", errors="replace"))
        if not cita:
            print(f"[{cid}] {prov}: CITA VACÍA")
            todas_exactas = False
            continue
        if cita in texto or cita.lower() in texto.lower():
            print(f"[{cid}] {prov}: EXACTA")
            continue
        todas_exactas = False
        ratio, pasaje = mejor_pasaje(cita, texto)
        if ratio >= UMBRAL_CASI:
            print(f"[{cid}] {prov}: CASI ({ratio:.0%}). Reemplaza la cita por el original:")
            print(f'      "{pasaje}"')
        else:
            print(f"[{cid}] {prov}: NO ENCONTRADA (mejor parecido {ratio:.0%}). No usar esta cita.")
    print("=" * 72)
    print("Todas exactas." if todas_exactas else "Hay citas por corregir o retirar.")
    return 0 if todas_exactas else 1


if __name__ == "__main__":
    sys.exit(main())
```

---

