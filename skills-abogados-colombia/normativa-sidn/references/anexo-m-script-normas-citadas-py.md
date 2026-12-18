# Anexo M · Script `scripts/normas_citadas.py`

Escríbelo tal cual (Write) antes del Paso 3.

```python
#!/usr/bin/env python3
"""Lista las normas que cita un texto (ley, exposición de motivos, ponencia, sentencia).

Uso:
    python3 normas_citadas.py <archivo.txt> [<archivo.txt> ...] [--paginas 21-24] [--excluir "Ley 1480 de 2011"]

Sirve para encontrar normas que el catálogo del SIDN no devuelve al buscar por tema (el SIDN
busca en títulos y descriptores, no en el texto). Cuenta las menciones de leyes, decretos,
resoluciones, actos legislativos y artículos de la Constitución, y al final imprime la lista
lista para pegar en SIDN.fichas([...]).
Con --paginas lee solo esas páginas de un texto con marcas [[página N]] (útil con el Diario
Oficial, que trae otras normas publicadas el mismo día).
Las referencias a la Constitución se detectan solo cuando el artículo y la palabra «Constitución»
(o «Carta») están cerca: revisa el texto para las demás.
"""
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

TIPOS = {
    "ley": "Ley", "ley estatutaria": "Ley", "ley organica": "Ley", "decreto": "Decreto", "decreto ley": "Decreto Ley",
    "decreto legislativo": "Decreto", "resolucion": "Resolución", "acto legislativo": "Acto Legislativo",
    "circular": "Circular", "circular externa": "Circular Externa", "acuerdo": "Acuerdo",
}
NORMA = re.compile(
    r"\b(ley(?:\s+estatutaria|\s+organica)?|decreto(?:\s+ley|\s+legislativo)?|resolucion|acto\s+legislativo|circular(?:\s+externa)?|acuerdo)"
    r"\s+(?:numero\s+|n[o°º]\.?\s*)?(\d{1,2}(?:\.\d{3})|\d{1,5})\s+(?:de|del)\s+(?:ano\s+)?(\d{4})\b")
CONSTITUCION = re.compile(r"\bart(?:iculo|\.)?s?\s+(\d{1,3})(?:\s*(?:,|y|e)\s*\d{1,3})*[^.;\n]{0,60}?(?:de\s+la\s+)?(?:constitucion|carta(?:\s+politica)?|c\.\s?p\.)")


def plano(t: str) -> str:
    t = unicodedata.normalize("NFD", t.lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")


def recortar(texto: str, pags):
    if not pags:
        return texto
    a, b = pags
    trozos = re.split(r"\[\[página (\d+)\]\]", texto)
    return "".join(trozos[i + 1] for i in range(1, len(trozos), 2) if a <= int(trozos[i]) <= b)


def main() -> int:
    args = sys.argv[1:]
    pags, excluir = None, set()
    if "--paginas" in args:
        i = args.index("--paginas")
        x, _, y = args[i + 1].partition("-")
        pags = (int(x), int(y or x))
        del args[i:i + 2]
    while "--excluir" in args:
        i = args.index("--excluir")
        excluir.add(plano(args[i + 1]))
        del args[i:i + 2]
    if not args:
        print(__doc__)
        return 2

    menciones, contexto = Counter(), {}
    articulos = Counter()
    for a in args:
        texto = recortar(Path(a).read_text(encoding="utf-8", errors="replace"), pags)
        texto = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", texto)  # palabras partidas
        llano = re.sub(r"\s+", " ", plano(texto))
        for m in NORMA.finditer(llano):
            if re.search(r"proyecto\s+de\s*$", llano[max(0, m.start() - 14):m.start()]):
                continue  # «Proyecto de Ley 089 de 2010» no es una ley
            tipo = TIPOS[re.sub(r"\s+", " ", m.group(1))]
            nombre = f"{tipo} {m.group(2).replace('.', '')} de {m.group(3)}"
            if plano(nombre) in excluir:
                continue
            menciones[nombre] += 1
            contexto.setdefault(nombre, llano[max(0, m.start() - 70):m.end() + 50])
        for m in CONSTITUCION.finditer(llano):
            for n in re.findall(r"\d{1,3}", re.split(r"constitucion|carta|c\. ?p\.", m.group(0))[0]):
                articulos[int(n)] += 1

    if not menciones and not articulos:
        print("No encontré normas citadas.")
        return 0
    print("NORMAS CITADAS (menciones)")
    for nombre, n in menciones.most_common():
        print(f"  {n:>3} · {nombre}   …{contexto[nombre][:110]}…")
    if articulos:
        print("\nCONSTITUCIÓN POLÍTICA, artículos citados: " + ", ".join(f"{k} ({v})" for k, v in sorted(articulos.items())))
    lista = [n for n, _ in menciones.most_common(25)] + (["Constitución Política"] if articulos else [])
    print("\nPara buscar sus fichas en el navegador:")
    print("await SIDN.fichas(" + str(lista).replace("'", '"') + ")")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

---

