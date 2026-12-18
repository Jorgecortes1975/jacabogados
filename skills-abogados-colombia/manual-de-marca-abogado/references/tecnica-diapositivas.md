# Técnica: construir el manual en Diapositivas sin sorpresas

Lo que sigue se observó al construir un manual completo en el tipo «Diapositivas» y se comparó con las instrucciones de ese tipo el 3 de diciembre de 2026. Las instrucciones del propio tipo (su SKILL.md y sus referencias, que llegan al crearlo) mandan sobre esta página: si algo cambió, sigue al tipo.

## Construcción

- **Un marco común para todas las páginas.** Cabecera, navegación, folio, pie y fondo se escriben una vez y se repiten idénticos; así un cambio se aplica a todas y ninguna página queda con la cabecera corrida.
  - Si puedes ejecutar código, genera las láminas con un script: un módulo con el marco y un archivo por capítulo (por ejemplo `paginas1.py`, `paginas2.py`) que escribe `project/slides/<id>.html`.
  - Si no, escribe el marco una vez y cópialo sin tocar en cada lámina. Lo que cambia (capítulo activo, número de página) va en una clase o en un texto.
- **Estilos compartidos** en `project/deck.css`: variables de color, escala tipográfica, componentes (etiquetas, tarjetas, mosaicos), animaciones. En cada lámina, solo posiciones y tamaños.
- **Tipografías.** Se declaran en el índice del deck (`faces` en `project/deck.json`), cuatro familias como máximo: las de Google Fonts por su enlace; las demás, con el archivo de la fuente subido.
- **Imágenes** (logotipos, monograma, retrato). Se suben como recursos del artefacto y se usan como `/_blob/<id>`. Guarda un diccionario nombre → id. Un SVG subido pierde sus bloques `<style>`: da el color con atributos (`fill="#1E1B18"`), como hace `scripts/texto_a_svg.py`.
- **Lienzo de 1920 × 1080.** Ningún texto por debajo de 24 px. En las maquetas (una hoja carta, una tarjeta, un correo), el texto pequeño se dibuja como barras grises y solo se escribe lo que se tiene que leer.
- **Anchos con holgura.** Fija el ancho de cada texto posicionado. El texto solo salta de línea en los espacios, y con otra fuente los saltos cambian: en el primer manual el ancho real salió hasta un 14 % mayor que el estimado.
- **El orden del código es el orden de pintura.** No hay `z-index`: lo que va después se pinta encima, así que el fondo es el primer hijo de la lámina.
- **Movimiento.** La regla normal de CSS es el aspecto terminado; el punto de partida va en `from` (o en `@starting-style`). El editor, las capturas y el PDF muestran la regla normal: si el estado final vive solo en la animación, el PDF sale con elementos invisibles o a medias.

## Lo que se rompe

| Síntoma | Causa | Solución |
|---|---|---|
| El fondo con líneas o textura no aparece | El tipo descarta `background-size`, `background-position`, los fondos con `url()` y el segundo degradado de una misma caja | Un SVG en línea como primer hijo de la lámina (un `<rect>` por línea) o una imagen subida |
| La letra condensada se ve normal | `font-stretch` y los anchos de la fuente variable no se aplicaron | Diseña con el ancho normal |
| Una caja pierde uno de sus bordes | Un segundo color o estilo de borde en la misma caja se descarta | El segundo borde es un `div` aparte (p. ej. una barra con `margin-top: -4px`) |
| El texto de un SVG sale en otra fuente o cortado | Dentro de un SVG no cargan las fuentes del deck | Letras como contornos (`scripts/texto_a_svg.py`) o rótulos como texto real encima del SVG |
| El SVG en línea no aparece | Pesa más de 52 KB, o trae script, `foreignObject` o direcciones externas | Simplifícalo o súbelo como imagen |
| La foto no se recorta como se quería | `object-position` no existe en el tipo y `object-fit` solo admite `cover` y `contain` | Recorta la imagen antes de subirla; usa `object-fit: contain` |
| Elementos desaparecen o se reordenan | Más de 24 elementos con `position:absolute` dentro de un mismo `div` | Repártelos en varios `div` hermanos (una maqueta, un `div` con su fondo). Un `div` posicionado sin fondo ni contenido en flujo, metido dentro de otro, se aplana y sus hijos vuelven a contar en el de afuera |
| La lámina queda de solo lectura | Más de 200 cajas, más de 15 `div` anidados o una etiqueta mal cerrada | En las maquetas, menos barras de texto simulado; si no alcanza, divide la página |
| Un elemento no sale en el PDF | Su estado final está solo en la animación | Ver «Movimiento», arriba |
| La publicación falla con conflicto | Dos publicaciones en paralelo, o el abogado guardó un cambio mientras tanto | Publica en serie, siempre con la versión que devolvió la anterior. Si el cambio fue suyo, vuelve a leer la lámina y rehaz tu cambio encima |

## Lo que edita el abogado se respeta

El abogado puede cambiar un texto o mover algo en el visor. Después de mostrar una entrega, antes de regenerar una lámina o de volver a publicarla, léela de nuevo. Si la cambió, lleva su cambio al script o corrige solo esa lámina. Un cambio de aspecto compartido va en `project/deck.css`, no lámina por lámina.

## Revisión de cada entrega

1. Haz capturas de las láminas nuevas antes de mostrarlas:
   - `node scripts/vista_previa.js <carpeta-del-deck> <id1,id2,...> [blobs.json] [salida]`. Es rápida y cerrada, como la vista previa que describen las instrucciones del tipo: sin red y sin JavaScript de la página. `blobs.json` dice qué archivo local corresponde a cada `/_blob/<id>`.
   - Esa vista solo usa las fuentes instaladas en el entorno. Si la letra de la marca no está, la captura sale con otra y los saltos de línea pueden cambiar: por eso la holgura.
   - Si tienes el emulador de artefactos, ese muestra el visor real.
2. Mira cada captura: textos que saltan de línea o se salen, solapes con la cabecera, la navegación o el pie, maquetas fuera de proporción. Pásale la revisión de director de arte (`vara-creativa.md`).
3. Corrige y vuelve a mirar solo las láminas que tocaste. Muestra la entrega cuando se vea bien.
4. Sin capturas (no hay Playwright ni emulador): revisa el código contra la tabla «Lo que se rompe», publica la entrega y pídele al abogado que te diga qué página ve mal.
5. Si algo se ve bien en la vista local y mal en el visor real, sospecha de la tabla de arriba.

## Logotipos en SVG

- Letras siempre como contornos (`scripts/texto_a_svg.py`), con la tipografía de la marca y su tracking. Si la fuente es variable, fija la instancia (`--eje wght=800`).
- El archivo de la fuente: descárgalo de Google Fonts si tu entorno puede; si no, pídeselo al abogado. Es el mismo .ttf que después se incrusta en el membrete.
- Mira el SVG antes de usarlo. Si a la fuente le falta una letra del nombre (una ñ, una tilde), sale un cuadro vacío: cambia de fuente.
- Desde la línea de comandos, el lienzo llega hasta la altura de la mayúscula. Si el nombre lleva mayúsculas con tilde (Ángela, Óscar), pasa `--margen` con un cuarto del tamaño (`--tam 100 --margen 25`) para que la tilde no se recorte.
- Guarda la geometría que imprime el script (ancho, alto, línea base, altura de mayúscula) en un JSON: sirve para alinear el recurso del logotipo con el del membrete o de la web.
- PNG para Word (monograma de 600 × 600 px, recurso de 2400 px de ancho): `rsvg-convert`, `cairosvg` o un navegador sin ventana, lo que tenga tu entorno (`membrete.md`).

## Retrato sin fondo

- `scripts/quitar_fondo.py retrato.jpg retrato-recortado.png` (modelo isnet-general-use por defecto; compara con u2net_human_seg si un borde queda mal).
- Revisa ampliado pelo, gafas, manos y hombros sobre fondo claro y oscuro.
- Úsalo sobre el fondo plano o la textura del sistema, nunca sobre degradados. En la página de fotografía muestra el recorte y el original.
- Si el modelo no descarga o no puedes ejecutar código, pídele al abogado la foto con el fondo ya quitado o usa el retrato original en un marco. No subas la foto a servicios de terceros.
