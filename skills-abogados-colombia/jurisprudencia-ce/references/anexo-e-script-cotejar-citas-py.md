# Anexo E · Script `scripts/cotejar_citas.py`

Escríbelo tal cual (Write) antes del Paso 4. Además del resultado (EXACTA, CASI, NO ENCONTRADA), dice en qué parte del documento está la cita: solo sirve como cita del Consejo de Estado la que está en una parte «Providencia · …».

```python
#!/usr/bin/env python3
"""Cotejo de citas textuales contra el texto de providencias del Consejo de Estado.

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

Además dice en qué parte del documento está la cita. El texto puede traer la
titulación de la relatoría (antes del encabezado: descriptores, extracto,
fuente formal), los votos particulares y las notas al pie (después de la línea
«NOTAS AL PIE» que ponen el Anexo F y el Anexo J). Una cita de esas partes
aparece como EXACTA pero NO es la regla de la Sala:
    PARTE: Providencia · <sección>        -> sirve como cita del Consejo de Estado.
    PARTE: Titulación de la relatoría     -> NO es texto de la providencia: buscar
                                             el pasaje en el cuerpo.
    PARTE: Firmas y lo que sigue          -> después de «…cúmplase»: firmas, constancias
                                             y, en los PDF, la titulación de un voto.
    PARTE: Anexo                          -> texto anexo: no es la razón de la Sala.
    PARTE: Voto particular                -> solo como aclaración o salvamento.
    PARTE: Notas al pie                   -> revisar a qué nota pertenece.
Código de salida 0 si todas son EXACTA y están en la providencia; 1 en otro caso.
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
ESP = r"[^\S\n]"  # espacio que no es salto de línea (incluye el espacio duro)
INICIO_CUERPO = re.compile(
    r"Consejer[oa]s?\s+[Pp]onente|CONSEJER[OA]S?\s+PONENTE|"
    r"Magistrad[oa]s?\s+[Pp]onente|MAGISTRAD[OA]S?\s+PONENTE|"
    r"Radicaci[óo]n\s*(?:n[úu]mero|No\.?|N[°º.]+)?\s*:|RADICACI[ÓO]N\s*(?:N[ÚU]MERO|No\.?|N[°º.]+)?\s*:|"
    r"Radicado\s*(?:n[úu]mero|No\.?|N[°º.]+)?\s*:|RADICADO\s*:|Referencia\s*:|REFERENCIA\s*:")
ROTULOS = ("REPÚBLICA DE COLOMBIA", "CONSEJO DE ESTADO")


def _espaciada(palabra: str) -> str:
    # «F A L L A» o «FALLA»
    return (ESP + "*").join(palabra)


def _titulo(palabras: str):
    # Título solo en su línea, con numeración opcional y hasta 60 caracteres más.
    return re.compile(r"^" + ESP + r"*(?:[IVX]+\.?|\d+\.?|[A-H]\.)?" + ESP + r"*(?:" + palabras + r")\b[^\n]{0,60}$", re.M)


# Parte resolutiva: «FALLA», «F A L L A», «RESUELVE», «DECIDE», «DISPONE», «LA SALA RESPONDE»
# o la fórmula que los precede. Se toma la ÚLTIMA antes de votos y notas: algunas
# providencias traen un índice al comienzo con los mismos títulos.
DECISION = re.compile(
    r"^" + ESP + r"*(?:[IVX]+\.?|\d+\.?)?" + ESP + r"*(?:" + "|".join(_espaciada(p) for p in ("FALLA", "RESUELVE", "DECIDE", "DISPONE"))
    + r"|LA SALA RESPONDE|La Sala responde)\b|administrando justicia en nombre de la Rep[úu]blica", re.M)
CONSIDERACIONES = _titulo(r"CONSIDERACIONES|Consideraciones")
ANTECEDENTES = _titulo(r"ANTECEDENTES|Antecedentes")
VOTO = re.compile(r"^" + ESP + r"*(?:SALVAMENTO|ACLARACI[ÓO]N)(?:" + ESP + r"+PARCIAL)?" + ESP + r"+DE(?:L)?" + ESP + r"+VOTO", re.M)
# Fórmula de cierre («Notifíquese y cúmplase», «Remítase…» en los conceptos): después vienen
# las firmas, las constancias y, en los PDF de la relatoría, la titulación de los votos.
CIERRE = re.compile(r"^[^\n]{0,60}\b(?:[Cc][úu]mplase|C[ÚU]MPLASE|Remítase|REMÍTASE)\b[^\n]{0,200}$", re.M)
ANEXO = re.compile(r"^" + ESP + r"*ANEXO\b", re.M)
NOTAS = re.compile(r"^" + ESP + r"*NOTAS AL PIE" + ESP + r"*$", re.M)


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
        # el encabezado empieza unas líneas antes del ponente («CONSEJO DE ESTADO», la Sala…)
        for rotulo in ROTULOS:
            p = crudo.rfind(rotulo, 0, cuerpo)
            if p >= 0 and cuerpo - p < 1500:
                cuerpo = p
                break
        if cuerpo > 0 and normalizar(crudo[:cuerpo]):
            marcas.append((0, "Titulación de la relatoría"))
    n = NOTAS.search(crudo, cuerpo)
    limite = n.start() if n else len(crudo)
    decisiones = [d.start() for d in DECISION.finditer(crudo, cuerpo, limite)]
    votos = [v.start() for v in VOTO.finditer(crudo, max(0, cuerpo - 1500), limite)]
    # ¿El documento entero es un voto? (su título está al comienzo, antes de cualquier decisión)
    v0 = next((v for v in votos if v < cuerpo + 4000), None)
    if v0 is not None and (not decisiones or v0 < decisiones[0]):
        marcas.append((min(v0, cuerpo), "Voto particular"))
    else:
        marcas.append((cuerpo, "Providencia · encabezado"))
        # un voto agregado después de la decisión cierra la providencia
        v = next((x for x in votos if decisiones and x > decisiones[0]), None)
        hasta = v if v is not None else limite
        dec = _ultimo(DECISION, crudo, cuerpo, hasta)
        con = _ultimo(CONSIDERACIONES, crudo, cuerpo, dec if dec is not None else hasta)
        ant = _ultimo(ANTECEDENTES, crudo, cuerpo, con if con is not None else (dec if dec is not None else hasta))
        for p, nombre in ((ant, "Antecedentes"), (con, "Consideraciones"), (dec, "Decisión")):
            if p is not None:
                marcas.append((p, "Providencia · " + nombre))
        # la última fórmula antes del voto: un ordinal puede decir «Cúmplase…» y sigue la decisión
        cierres = list(CIERRE.finditer(crudo, dec + 1, hasta)) if dec is not None else []
        cierre = cierres[-1] if cierres else None
        if cierre:
            marcas.append((cierre.end(), "Firmas y lo que sigue"))
        a = ANEXO.search(crudo, (dec if dec is not None else cuerpo) + 1, hasta)
        if a:
            marcas.append((a.start(), "Anexo"))
        if v is not None:
            marcas.append((v, "Voto particular"))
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
            # si aparece más de una vez, prefiere la aparición dentro de la providencia
            apariciones, desde = [], 0
            tl, cl = texto.lower(), cita.lower()
            while True:
                k = tl.find(cl, desde)
                if k < 0:
                    break
                apariciones.append(k)
                desde = k + 1
            nombres = [parte_de(k, marcas) for k in apariciones]
            en_providencia = [n for n in nombres if n.startswith("Providencia")]
            parte = en_providencia[0] if en_providencia else nombres[0]
            print(f"[{cid}] {prov}: EXACTA · PARTE: {parte}")
            if not parte.startswith("Providencia"):
                todo_bien = False
                print("      OJO: no está en el cuerpo de la providencia. No es la regla de la Sala"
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
    print("Todas exactas y en la providencia." if todo_bien else "Hay citas por corregir, retirar o revisar.")
    return 0 if todo_bien else 1


if __name__ == "__main__":
    sys.exit(main())
```

- **Textos de PDF:** el número de una llamada de nota puede quedar pegado a la palabra («antecedentes1.») y las notas quedan al pie de cada página, sin la línea «NOTAS AL PIE». Si una cita sale CASI solo por ese número, la cita sin el número es la correcta: dilo en Advertencias. Si puedes, usa el Word original (botón «Descargar» de SAMAI) en lugar del PDF.
