# Anexo N · Script `scripts/prellenar_entrega.py`

Escríbelo tal cual (Write) antes del Paso 5.

```python
#!/usr/bin/env python3
"""Arma el borrador de entrega.json (Anexo I) con los datos exportados del SIDN.

Uso:
    python3 prellenar_entrega.py --normas datos/normas.json [datos/fichas.json ...]
        [--libros datos/libros.json] [--indices indices.json]
        [--nucleo "Ley 1480 de 2011" ...] [--complementarias "Ley 1328 de 2009" ...]
        [--historia "Ley 1480 de 2011" ...] [--desarrollo "Ley 1480 de 2011" ...]
        [--max-libros 8] [--pregunta "..."] [--uso "..."] [--periodo "..."] [--titulo "..."]
        --salida entrega.json

Llena: datos de la consulta, tabla de normas (en orden jerárquico, con su rol), historia
legislativa (con el estado de cada enlace), reglamentación, modificaciones y jurisprudencia
según el SIDN, doctrina (con lo que encontró buscar_indices.py), búsquedas realizadas,
advertencias automáticas y fuentes. Deja en "pendientes" lo que Claude debe completar a mano
(respuesta corta, citas cotejadas, epígrafes y vigencia confirmados); generar_docx.js avisa si
quedan pendientes.
"""
import json
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

JERARQUIA = ["constitucion", "acto legislativo", "ley", "decreto ley", "decreto", "resolucion", "circular externa",
             "circular", "acuerdo", "directiva", "documento conpes", "instruccion", "proyecto"]
SECCIONES = [("Desarrollo Normativo", "Reglamenta"), ("Modificaciones", "Modifica"), ("Derogatorias", "Deroga"),
             ("Jurisprudencia", "Jurisprudencia")]
REFERENCIA = re.compile(r"(Sentencia\s+[A-Z]{1,2}-?\s?\d+[-/]\d{2,4}|(?:Decreto Ley|Decreto|Ley|Resoluci[oó]n|Acto Legislativo|Circular(?: Externa)?|Acuerdo)\s+\d[\d.]*\s+de\s+\d{4})")


def plano(t):
    t = unicodedata.normalize("NFD", str(t or "").lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn").strip()


def nivel(nombre):
    p = plano(nombre)
    return next((i for i, k in enumerate(JERARQUIA) if p.startswith(k)), len(JERARQUIA))


def anno(nombre):
    m = re.search(r"(\d{4})\s*$", nombre or "")
    return int(m.group(1)) if m else 0


def fecha(s):
    return (s or "").split(", ", 1)[-1]


def opciones(args):
    o, clave = {}, None
    for a in args:
        if a.startswith("--"):
            clave = a[2:]
            o.setdefault(clave, [])
        elif clave:
            o[clave].append(a)
    return o


def ejemplares(lista):
    salida = []
    for e in lista or []:
        partes = [x.strip() for x in e.split(" - ")]
        codigo = partes[0]
        veces = re.search(r"\(x(\d+)\)", e)
        n = int(veces.group(1)) if veces else 1
        estado = "disponible" if "Disponible" in e else (next((x for x in partes if x.startswith("Prestado")), "no disponible").lower())
        salida.append(f"{codigo}: {n} {estado}" if n > 1 else f"{codigo}: {estado}")
    return "; ".join(salida)


def legible(filtros):
    nombres = {"tipo_norma": "Tipo", "TipoNorma_Id": "Tipo (id)", "Titulo": "Título", "Tema": "Tema", "Anno": "Año",
               "NumeroNorma": "Número", "OrderBy": "Orden", "Autor": "Autor", "norma": "Ficha"}
    ordenes = {"Piramidal": "orden jerárquico", "FechaExpedicion": "por fecha de expedición", "AnnoPublicacion": "por año",
               "Titulo": "por título", "AnoyNumero": "por año y número", "NumeroYAno": "por número y año"}
    partes = []
    for k, v in (filtros or {}).items():
        if v in ("", None) or k in ("NumeroResultados", "OrderType", "BibliotecaRed"):
            continue
        if k == "OrderBy":
            partes.append(ordenes.get(v, f"orden {v}"))
            continue
        partes.append(f"{nombres.get(k, k)} «{v}»" if k in ("Titulo", "Tema", "Autor") else f"{nombres.get(k, k)} {v}")
    return " · ".join(partes)


def numeros(texto):
    """Números de proyecto «155/92» de un texto, antes de la palabra Gaceta: {(155, "92")}."""
    parte = re.split(r"gaceta", texto or "", flags=re.I)[0]
    return {(int(n), a[-2:]) for n, a in re.findall(r"(\d+)\s*/\s*(\d{2,4})", parte)}


def proyecto_base(r, ant):
    """Exposición de motivos y ponencia de primer debate del proyecto que se volvió ley.

    Con una sola «Publicación Proyecto» es esa (como siempre). Con proyectos acumulados (Ley 100 de 1993:
    11), la del proyecto que la ficha da en Observaciones («Proyecto Senado: 155/92») o en la línea del
    proyecto; si ninguna lo nombra, la única que no dice «Acumulado». Devuelve (base, exposición, ponencia,
    número de publicaciones); base es [] si no hay acumulados."""
    pubs = [e for e in ant if plano(e["texto"]).startswith("publicacion proyecto")]
    if len(pubs) <= 1:
        return [], (pubs[0] if pubs else None), None, len(pubs)
    ficha = " ".join(v for v in r.values() if isinstance(v, str))  # Observaciones llega pegado a otro campo
    base = [(c, int(n), a[-2:]) for c, n, a in re.findall(r"Proyecto\s+(Senado|C[aá]mara)\s*:\s*(\d+)\s*/\s*(\d{2,4})", ficha, re.I)]
    linea = next((e["texto"] for e in ant if not e.get("url") and not re.search(r"gaceta", e["texto"], re.I)), "")
    claves = {(n, a) for _, n, a in base} | numeros(linea)
    expo = [e for e in pubs if numeros(e["texto"]) & claves]
    if len(expo) != 1:
        expo = [e for e in pubs if "acumulad" not in plano(e["texto"])]
    ponencias = [e for e in ant if re.match(r"(informe\s+(de\s+)?)?ponencia\s+(para\s+)?primer\s+debate", plano(e["texto"]))]
    pon = [e for e in ponencias if numeros(e["texto"]) & claves] or [e for e in ponencias if "conjunt" in plano(e["texto"])]
    nombre = " y ".join(f"{n}/{a} {c.capitalize().replace('Camara', 'Cámara')}" for c, n, a in base) or linea or "proyecto que se volvió ley"
    return [nombre], (expo[0] if len(expo) == 1 else None), (pon[0] if len(pon) == 1 else None), len(pubs)


def main() -> int:
    o = opciones(sys.argv[1:])
    if "salida" not in o or "normas" not in o:
        print(__doc__)
        return 2
    normas, busquedas, faltantes = {}, [], []
    for ruta in o["normas"]:
        d = json.loads(Path(ruta).read_text(encoding="utf-8"))
        for r in d.get("resultados", []):
            normas.setdefault(r["norma"], r)
        for f in d.get("formulaciones") or [{"filtros": d.get("filtros"), "total": d.get("total"), "enlace_consulta": d.get("enlace_consulta")}]:
            busquedas.append({"catalogo": "Normas", "filtros": legible(f.get("filtros")),
                              "resultados": f"{f.get('total')}" if f.get("total") else "no está en el SIDN", "enlace": f.get("enlace_consulta")})
        faltantes += d.get("no_encontradas", [])
    libros = {"resultados": []}
    if o.get("libros"):
        libros = json.loads(Path(o["libros"][0]).read_text(encoding="utf-8"))
        for f in libros.get("formulaciones") or [{"filtros": libros.get("filtros"), "total": libros.get("total"), "enlace_consulta": libros.get("enlace_consulta")}]:
            busquedas.append({"catalogo": "Libros", "filtros": legible(f.get("filtros")), "resultados": f.get("total"), "enlace": f.get("enlace_consulta")})
    indices = json.loads(Path(o["indices"][0]).read_text(encoding="utf-8")) if o.get("indices") else {}

    def buscar_norma(nombre):
        p = plano(nombre)
        return next((r for k, r in normas.items() if plano(k) == p or plano(k).startswith(p)), None)

    nucleo = o.get("nucleo", [])
    complementarias = o.get("complementarias", [])
    elegidas = [(n, "Núcleo") for n in nucleo] + [(n, "Complementaria") for n in complementarias]
    if not elegidas:
        elegidas = [(n, "") for n in normas]
    pendientes, advertencias, fuentes = ["respuesta_corta", "citas (cotejadas con cotejar_citas.py)"], [], []

    filas = []
    for nombre, rol in elegidas:
        r = buscar_norma(nombre)
        if not r:
            faltantes.append(nombre)
            continue
        mods = [e["texto"].split(".")[0] for e in r.get("secciones", {}).get("Modificaciones", [])]
        estado = (r.get("Vigencia") or "La ficha del SIDN no trae nota de vigencia.")
        if mods:
            estado += " Modificaciones según el SIDN: " + "; ".join(mods[:6]) + ("…" if len(mods) > 6 else "") + "."
        nombre_norma = re.sub(r"^Constitución Política (\d{4}) de \1$", r"Constitución Política de \1", r["norma"])
        filas.append({"norma": nombre_norma, "rol": rol, "expedicion": fecha(r.get("Expedido en")),
                      "publicacion": (r.get("Publicado en") or "").replace("Diario Oficial No. ", "D.O. ").replace("Gaceta del Congreso No. ", "Gaceta "),
                      "url_texto": r.get("texto_completo"), "objeto": r.get("Título", ""), "estado": estado,
                      "verificacion": "Ficha del SIDN (texto no leído)"})
        if rol != "Complementaria":
            pendientes.append(f"{nombre_norma}: confirmar epígrafe y fecha en el texto oficial, vigencia en SUIN y verificación")
        if r.get("texto_completo"):
            fuentes.append({"titulo": f"{nombre_norma}, texto en el SIDN", "url": r["texto_completo"],
                            "mostrar": "sidn.ramajudicial.gov.co/…/" + r["texto_completo"].split("/")[-1].replace("%20", " ")})
        dudosos = sum(1 for v in r.get("secciones", {}).values() for e in v if e.get("coincide") is False)
        if dudosos:
            advertencias.append(f"**Enlaces del SIDN:** la ficha de {nombre_norma} trae {dudosos} enlace(s) que no corresponden a su texto; no se usaron.")
    filas.sort(key=lambda f: (0 if f["rol"] == "Núcleo" else 1, nivel(f["norma"]), anno(f["norma"])))

    historia = []
    for nombre in o.get("historia", []):
        r = buscar_norma(nombre)
        ant = (r or {}).get("secciones", {}).get("Antecedentes Legislativos", [])
        if not ant:
            continue
        base, expo, pon, n_pubs = proyecto_base(r, ant)
        proyecto = next((e["texto"] for e in ant if not e.get("url") and not (base and re.search(r"gaceta", e["texto"], re.I))), "")
        if base and not proyecto:
            proyecto = f"Proyecto {base[0]} (Observaciones de la ficha)"
        etapas, malos = [], 0
        for e in ant:
            if not e.get("url") and e["texto"] == proyecto:
                continue
            m = re.match(r"(.*?)[.\s-]*(Gaceta\s.*)$", e["texto"])
            estado = {True: "Coincide", False: "No coincide", None: "Sin enlace"}[e.get("coincide")]
            malos += e.get("coincide") is False
            etapas.append({"etapa": (m.group(1) if m else e["texto"]).strip(" .-"), "gaceta": m.group(2) if m else "",
                           "url": e.get("url") if e.get("coincide") is not False else None, "enlace": estado})
        nota = f"{sum(1 for e in etapas if e['enlace'] == 'Coincide')} de {len(etapas)} enlaces coinciden con la gaceta que indican."
        if malos:
            nota += f" {malos} no coinciden: búscalos con SIDN.gaceta(número, año) y marca «Corregido con la ruta oficial»."
        if base:
            nota += (f" Proyectos acumulados ({n_pubs} «Publicación Proyecto»): la ley salió del proyecto {base[0]}; no tomes la primera gaceta de la lista."
                     + (f" Exposición de motivos: «{expo['texto']}»." if expo else " No se sabe cuál de las publicaciones es la suya: léelo en la ponencia para primer debate.")
                     + (" No tiene enlace en la ficha: búscala con SIDN.gaceta(número, año); si no está en el SIDN, dilo en Advertencias y toma el porqué de la ponencia, citada como ponencia y no como exposición de motivos." if expo and not expo.get("url") else "")
                     + (f" Ponencia para primer debate: «{pon['texto']}»." if pon else ""))
            advertencias.append(f"**Proyectos acumulados:** {r['norma']} se tramitó con {n_pubs} proyectos acumulados; la exposición de motivos es la del proyecto {base[0]}, no la de la primera gaceta de la ficha.")
            pendientes.append(f"{r['norma']}: confirmar en la gaceta que la exposición de motivos es la del proyecto {base[0]} e indicar gaceta y páginas")
        else:
            pendientes.append(f"{r['norma']}: indicar dónde está la exposición de motivos (gaceta y páginas)")
        historia.append({"norma": r["norma"], "proyecto": proyecto, "etapas": etapas, "nota": nota})

    desarrollo = []
    for nombre in o.get("desarrollo", nucleo):
        r = buscar_norma(nombre)
        if not r:
            continue
        items = []
        for seccion, tipo in SECCIONES:
            for e in r.get("secciones", {}).get(seccion, []):
                m = REFERENCIA.search(e["texto"])
                ref = m.group(1) if m else e["texto"].split(".")[0]
                resto = (e["texto"].replace(ref, "", 1) if m else e["texto"][len(ref):]).strip(" .,;-")
                items.append({"tipo": tipo, "referencia": ref, "texto": (resto or "—")[:260]})
        if items:
            total = len(items)
            desarrollo.append({"norma": r["norma"], "items": items[:15],
                               "nota": ("Lista tomada de la ficha del SIDN; confirma en SUIN-Juriscol lo que vayas a usar."
                                        + (f" Se muestran 15 de {total}." if total > 15 else ""))})

    def puntaje(lb):  # primero las obras cuyo índice trata el tema, luego las de índice revisado, luego las más recientes
        ind = indices.get(lb.get("id"))
        return -(bool(ind) and ind.get("total_coincidencias", 0) > 0), -bool(ind), -anno(lb.get("publicacion", ""))
    maximo = int((o.get("max-libros") or ["8"])[0])
    doctrina = []
    for lb in sorted(libros.get("resultados", []), key=puntaje)[:maximo]:
        ind = indices.get(lb.get("id"), {})
        lineas = [f"p. {h['pagina']} · {h['entrada'][:95]}{'…' if len(h['entrada']) > 95 else ''}" for h in ind.get("coincidencias", [])[:3]]
        doctrina.append({"titulo": lb.get("titulo"), "autor": lb.get("Autor(es)") or lb.get("Autor Corporativo") or "",
                         "edicion": (lb.get("publicacion") or "").split(" : ")[-1], "signatura": "Signatura " + (lb.get("signatura") or "").replace(" n/a", ""),
                         "ejemplares": ejemplares(lb.get("ejemplares")), "url_tabla": lb.get("tabla_contenido"), "indice": lineas})

    for f in faltantes:
        advertencias.append(f"**Fuera del SIDN:** {f} no aparece en el catálogo; consúltala en SUIN-Juriscol.")
    if complementarias:
        advertencias.append("**Normas complementarias:** salen de la ficha del SIDN y no se leyeron completas; confirma su texto y vigencia antes de citarlas.")
    if doctrina:
        advertencias.append("**Doctrina:** el SIDN publica solo el índice de cada libro; las páginas indicadas vienen de ese índice. Para leer la obra: ejemplar en la biblioteca indicada o Biblioteca Virtual (servidores judiciales).")

    hoy = date.today().strftime("%d/%m/%Y")
    catalogos = "Normas" + (" y Libros" if libros.get("resultados") else "")
    entrega = {
        "titulo": (o.get("titulo") or ["Fundamentos normativos y doctrinarios"])[0],
        "subtitulo": f"{catalogos} · SIDN de la Rama Judicial",
        "titulo_corto": (o.get("titulo") or ["Investigación SIDN"])[0][:60],
        "consulta": [["Pregunta", " ".join(o.get("pregunta", [])) or "…"], ["Catálogos", catalogos],
                     ["Periodo", " ".join(o.get("periodo", [])) or "Sin límite de fechas"], ["Uso", " ".join(o.get("uso", [])) or "…"],
                     ["Fuente", f"SIDN · Sistema Nacional de Bibliotecas Judiciales (sidn.ramajudicial.gov.co), consultado el {hoy}"]],
        "respuesta_titulo": "Síntesis" if len(filas) > 2 else "Respuesta corta",
        "respuesta_corta": "",
        "normas": filas,
        "normas_titulo": "Mapa normativo" if len(filas) > 2 else "Normas",
        "citas": [],
        "historia": historia,
        "desarrollo": desarrollo,
        "doctrina": doctrina,
        "doctrina_nota": "Ordenada por pertinencia: primero las obras cuyo índice trata el tema, luego las más recientes.",
        "notas_uso": [],
        "advertencias": advertencias,
        "busqueda": busquedas,
        "fuentes": fuentes + [{"titulo": "Búsqueda de normas del SIDN", "url": "https://sidn.ramajudicial.gov.co/Legislacion/BusquedaNormatividades"}],
        "pie": f"Documento de apoyo a la investigación. La decisión de qué citar y cómo argumentar es del abogado. Consulta del SIDN del {hoy}.",
        "pendientes": pendientes,
    }
    Path(o["salida"][0]).write_text(json.dumps(entrega, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Borrador en {o['salida'][0]}: {len(filas)} normas, {len(historia)} historias, {len(desarrollo)} grupos de desarrollo, {len(doctrina)} libros.")
    print("PENDIENTES (complétalos y bórralos de la lista):")
    for p in pendientes:
        print(f"  - {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

---

Autor: Juan David Vergara Melo · @vergarameloabogado · versión 2.0 (28 nov 2026) · basada en la estructura de la skill jurisprudencia-csj
