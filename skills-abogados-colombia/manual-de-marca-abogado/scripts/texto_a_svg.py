#!/usr/bin/env python3
"""Convierte un texto en contornos SVG (paths), con la tipografía de la marca.

Para logotipos y monogramas: las letras quedan dibujadas, sin depender de que la
fuente esté instalada, y el SVG sirve en Diapositivas (que no acepta <text> en SVG
en línea), en Word y en la web.

Uso en línea de comandos:
  python3 texto_a_svg.py --fuente Bricolage.ttf --texto "Laura Gómez" \
      --tam 100 --tracking -0.025 --eje wght=800 --color "#1E1B18" --salida nombre.svg

Uso como módulo (para componer logotipos con marco, renglón, manijas, etc.):
  from texto_a_svg import Fuente
  f = Fuente("Bricolage.ttf", ejes={"wght": 800})
  d, ancho = f.trazo("VM", tam=84, x=0, y=100, tracking=-0.03)   # d = atributo d del <path>
  f.altura_mayus(84)                                              # altura de mayúscula en px

Imprime un JSON con ancho, alto, altura de mayúscula y línea base, para calcular
márgenes, resguardo y la posición del recurso gráfico.

Requiere: pip install fonttools uharfbuzz --break-system-packages
Fuentes variables: pasa --eje wght=800 (y otros ejes) y el script fija esa instancia.
"""
import argparse, io, json, sys

try:
    import uharfbuzz as hb
    from fontTools.ttLib import TTFont
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
except ImportError:
    sys.exit("FALTAN PAQUETES: pip install fonttools uharfbuzz --break-system-packages")


class Fuente:
    def __init__(self, ruta, ejes=None):
        tt = TTFont(ruta)
        if ejes and "fvar" in tt:
            from fontTools.varLib.instancer import instantiateVariableFont
            tt = instantiateVariableFont(tt, ejes)
        buf = io.BytesIO(); tt.save(buf); datos = buf.getvalue()
        self.tt = TTFont(io.BytesIO(datos))
        self.upm = self.tt["head"].unitsPerEm
        self.glifos = self.tt.getGlyphSet()
        self.orden = self.tt.getGlyphOrder()
        self.hb = hb.Font(hb.Face(hb.Blob(datos)))
        os2 = self.tt["OS/2"]
        self.cap = getattr(os2, "sCapHeight", 0) or int(self.upm * 0.7)

    def altura_mayus(self, tam):
        return self.cap / self.upm * tam

    def trazo(self, texto, tam, x=0.0, y=0.0, tracking=0.0):
        """Devuelve (d, ancho). y es la línea base. tracking en em (−0.025 = −2,5 %)."""
        buf = hb.Buffer(); buf.add_str(texto); buf.guess_segment_properties()
        hb.shape(self.hb, buf, {"kern": True, "liga": True})
        esc = tam / self.upm; cx = x; partes = []
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            nombre = self.orden[info.codepoint]
            pen = SVGPathPen(self.glifos)
            self.glifos[nombre].draw(TransformPen(pen, (esc, 0, 0, -esc, cx + pos.x_offset * esc, y - pos.y_offset * esc)))
            partes.append(pen.getCommands())
            cx += pos.x_advance * esc + tracking * tam
        ancho = cx - x - (tracking * tam if texto else 0)
        return " ".join(p for p in partes if p), ancho


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fuente", required=True)
    ap.add_argument("--texto", required=True)
    ap.add_argument("--tam", type=float, default=100)
    ap.add_argument("--tracking", type=float, default=0.0)
    ap.add_argument("--eje", action="append", default=[], help="eje=valor, p. ej. wght=800")
    ap.add_argument("--color", default="#1E1B18")
    ap.add_argument("--margen", type=float, default=0.0)
    ap.add_argument("--salida", required=True)
    a = ap.parse_args()
    ejes = {k: float(v) for k, v in (e.split("=") for e in a.eje)}
    f = Fuente(a.fuente, ejes)
    cap = f.altura_mayus(a.tam)
    m = a.margen
    d, ancho = f.trazo(a.texto, a.tam, m, m + cap, a.tracking)
    desc = 0.25 * a.tam  # holgura para descendentes (g, p, y)
    W, H = ancho + 2 * m, cap + desc + 2 * m
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} {H:.1f}" '
           f'width="{W:.0f}" height="{H:.0f}"><path d="{d}" fill="{a.color}"></path></svg>')
    open(a.salida, "w").write(svg)
    print(json.dumps({"salida": a.salida, "ancho": round(W, 1), "alto": round(H, 1),
                      "altura_mayuscula": round(cap, 1), "linea_base": round(m + cap, 1),
                      "bytes": len(svg)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
