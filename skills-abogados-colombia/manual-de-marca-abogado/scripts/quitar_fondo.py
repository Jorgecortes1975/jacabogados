#!/usr/bin/env python3
"""Quita el fondo de un retrato y deja un PNG transparente, recortado a la figura.

Uso:
  python3 quitar_fondo.py retrato.jpg retrato-recortado.png [--modelo isnet-general-use] [--margen 12]

- Modelo por defecto: isnet-general-use (en las pruebas respetó mejor el pelo, las
  gafas y los bordes del traje que u2net_human_seg). Si un borde queda mal, prueba
  --modelo u2net_human_seg y compara.
- La primera vez descarga el modelo (unos 170 MB) a ~/.u2net. Si la red no lo
  permite, dilo y pide al abogado una foto con el fondo ya quitado.
- Recorta el lienzo a la figura (más un margen en px) para que la imagen no traiga
  aire transparente: así se coloca con object-fit: contain sin object-position.
- Imprime un JSON con el tamaño final y la proporción.

Revisa siempre el resultado ampliado (pelo, gafas, manos, hombros) sobre un fondo
oscuro y uno claro antes de usarlo. Conserva la foto original en el manual.

Requiere: pip install "rembg[cpu]" pillow --break-system-packages
"""
import argparse, json, sys

try:
    from PIL import Image
    from rembg import new_session, remove
except ImportError:
    sys.exit('FALTAN PAQUETES: pip install "rembg[cpu]" pillow --break-system-packages')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada")
    ap.add_argument("salida")
    ap.add_argument("--modelo", default="isnet-general-use")
    ap.add_argument("--margen", type=int, default=12)
    ap.add_argument("--max", type=int, default=2000, help="lado mayor máximo del PNG")
    a = ap.parse_args()

    img = Image.open(a.entrada).convert("RGB")
    out = remove(img, session=new_session(a.modelo))
    caja = out.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    if caja:
        x0, y0, x1, y1 = caja
        m = a.margen
        out = out.crop((max(0, x0 - m), max(0, y0 - m), min(out.width, x1 + m), min(out.height, y1 + m)))
    if max(out.size) > a.max:
        out.thumbnail((a.max, a.max), Image.LANCZOS)
    out.save(a.salida, optimize=True)
    print(json.dumps({"salida": a.salida, "modelo": a.modelo, "ancho": out.width,
                      "alto": out.height, "proporcion": round(out.width / out.height, 3)}))


if __name__ == "__main__":
    main()
