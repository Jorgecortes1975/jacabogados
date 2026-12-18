# Anexo E · Script `scripts/cotejar_citas.py`

Escríbelo tal cual (Write) antes del Paso 4. Además del resultado (EXACTA, CASI, NO ENCONTRADA), dice en qué parte del documento está la cita: solo sirve como cita de la Corte la que está en una parte «Sentencia · …».

```python
#!/usr/bin/env python3
"""Cotejo de citas textuales contra el texto de sentencias de la Corte Constitucional.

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

Además dice en qué parte del documento está la cita. El .htm de la relatoría
trae en el mismo archivo los descriptores de la relatoría (antes del
encabezado), los salvamentos y aclaraciones de voto y las notas al pie. Una
cita de esas partes aparece como EXACTA pero NO es la regla de la Corte:
    PARTE: Sentencia · <sección>          -> sirve como cita de la Corte.
    PARTE: Descriptores de la relatoría   -> NO es texto de la Corte: buscar
                                             el pasaje en el cuerpo.
    PARTE: Anexo                          -> texto anexo (p. ej., el proyecto de
                                             ley revisado): no es la razón de la Corte.
    PARTE: Voto particular                -> solo como voto particular.
    PARTE: Notas al pie                   -> revisar a qué nota pertenece.
Código de salida 0 si todas son EXACTA y están en la sentencia; 1 en otro caso.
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

# Marcas para ubicar las partes del documento (sobre el texto con saltos de línea).
INICIO_CUERPO = re.compile(
    r"Referencia\s*:|REFERENCIA\s*:|Ref\.\s*:|Expedientes?\s*:?\s*[TD]-|"
    r"Magistrad[oa]s?\s+(?:[Pp]onente|[Ss]ustanciador)|MAGISTRAD[OA]\s+(?:PONENTE|SUSTANCIADOR)")
# Títulos de la sentencia. Algunas traen un índice al comienzo con los mismos
# títulos; por eso se ubica primero RESUELVE y cada título es el ÚLTIMO que
# aparece antes del siguiente.
def _titulo(palabras: str):
    return re.compile(r"^[^\S\n]*(?:[IVX]+\.?|\d+\.)?[^\S\n]*(?:" + palabras + r")\b", re.M)


RESUELVE = re.compile(r"^[^\S\n]*RESUELVE\b", re.M)
DECISION = _titulo(r"DECISI[ÓO]N")
CONSIDERACIONES = _titulo("CONSIDERACIONES")
ANTECEDENTES = _titulo("ANTECEDENTES")
VOTO = re.compile(r"^[^\S\n]*(?:SALVAMENTO|ACLARACI[ÓO]N)(?: PARCIAL)? DE(?:L)? VOTO", re.M)
ANEXO = re.compile(r"^[^\S\n]*ANEXO\b", re.M)
NOTAS = re.compile(r"^[^\S\n]*\[1\]", re.M)


def _ultimo(rx, texto: str, desde: int, hasta: int):
    pos = None
    for m in rx.finditer(texto, desde, hasta):
        pos = m.start()
    return pos


def normalizar(texto: str) -> str:
    texto = unicodedata.normalize("NFC", texto)
    for a, b in REEMPLAZOS.items():
        texto = texto.replace(a, b)
    texto = re.sub(ANCHO_CERO, "", texto)
    # palabras partidas al final de línea: "provi-\ndencia" -> "providencia"
    texto = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", texto)
    texto = re.sub(r"\s+", " ", texto)
    return texto.strip().strip('"').strip()


def partes(crudo: str):
    """Devuelve [(posición en el texto normalizado, nombre de la parte)] en orden."""
    crudo = unicodedata.normalize("NFC", crudo)
    marcas = []
    m = INICIO_CUERPO.search(crudo)
    cuerpo = m.start() if m else 0
    if cuerpo > 0:
        # el encabezado empieza unas líneas antes de «Referencia» (República, Corte, Sala)
        for rotulo in ("REPÚBLICA DE COLOMBIA", "CORTE CONSTITUCIONAL"):
            p = crudo.rfind(rotulo, 0, cuerpo)
            if p >= 0 and cuerpo - p < 1500:
                cuerpo = p
                break
        marcas.append((0, "Descriptores de la relatoría"))
    marcas.append((cuerpo, "Sentencia · encabezado"))
    r = RESUELVE.search(crudo, cuerpo)
    tope = r.start() if r else len(crudo)
    dec = _ultimo(DECISION, crudo, cuerpo, tope)
    if dec is None and r:
        dec = r.start()
    hasta = dec if dec is not None else tope
    con = _ultimo(CONSIDERACIONES, crudo, cuerpo, hasta)
    ant = _ultimo(ANTECEDENTES, crudo, cuerpo, con if con is not None else hasta)
    for p, nombre in ((ant, "Antecedentes"), (con, "Consideraciones"), (dec, "Decisión")):
        if p is not None:
            marcas.append((p, "Sentencia · " + nombre))
    fin_decision = (dec if dec is not None else cuerpo) + 1
    a = ANEXO.search(crudo, fin_decision)
    if a:
        marcas.append((a.start(), "Anexo"))
    v = VOTO.search(crudo, fin_decision)
    if v:
        marcas.append((v.start(), "Voto particular"))
    n = NOTAS.search(crudo, fin_decision)
    if n:
        marcas.append((n.start(), "Notas al pie"))
    marcas.sort()
    return [(len(normalizar(crudo[:p])) if p else 0, nombre) for p, nombre in marcas]


def parte_de(pos: int, marcas) -> str:
    nombre = marcas[0][1] if marcas else "?"
    for p, n in marcas:
        if pos >= p:
            nombre = n
    return nombre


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
    todo_bien = True
    cache = {}
    print(f"COTEJO DE CITAS · {len(citas)} citas")
    print("=" * 72)
    for c in citas:
        cid = c.get("id", "?")
        prov = c.get("providencia", "?")
        archivo = carpeta / c.get("archivo", "")
        cita = normalizar(c.get("cita", ""))
        if not archivo.is_file():
            print(f"[{cid}] {prov}: SIN ARCHIVO ({archivo})")
            todo_bien = False
            continue
        if archivo not in cache:
            crudo = archivo.read_text(encoding="utf-8", errors="replace")
            cache[archivo] = (normalizar(crudo), partes(crudo))
        texto, marcas = cache[archivo]
        if not cita:
            print(f"[{cid}] {prov}: CITA VACÍA")
            todo_bien = False
            continue
        pos = texto.find(cita)
        if pos < 0:
            pos = texto.lower().find(cita.lower())
        if pos >= 0:
            # si aparece más de una vez, prefiere la aparición dentro de la sentencia
            apariciones, desde = [], 0
            tl, cl = texto.lower(), cita.lower()
            while True:
                k = tl.find(cl, desde)
                if k < 0:
                    break
                apariciones.append(k)
                desde = k + 1
            nombres = [parte_de(k, marcas) for k in apariciones]
            en_sentencia = [n for n in nombres if n.startswith("Sentencia")]
            parte = en_sentencia[0] if en_sentencia else nombres[0]
            print(f"[{cid}] {prov}: EXACTA · PARTE: {parte}")
            if not parte.startswith("Sentencia"):
                todo_bien = False
                print("      OJO: no está en el cuerpo de la sentencia. No es la regla de la Corte"
                      " (ver el encabezado de este script).")
            continue
        todo_bien = False
        ratio, pasaje = mejor_pasaje(cita, texto)
        if ratio >= UMBRAL_CASI:
            parte = parte_de(texto.find(pasaje), marcas)
            print(f"[{cid}] {prov}: CASI ({ratio:.0%}) · PARTE: {parte}. Reemplaza la cita por el original:")
            print(f'      "{pasaje}"')
        else:
            print(f"[{cid}] {prov}: NO ENCONTRADA (mejor parecido {ratio:.0%}). No usar esta cita.")
    print("=" * 72)
    print("Todas exactas y en la sentencia." if todo_bien else "Hay citas por corregir, retirar o revisar.")
    return 0 if todo_bien else 1


if __name__ == "__main__":
    sys.exit(main())
```
