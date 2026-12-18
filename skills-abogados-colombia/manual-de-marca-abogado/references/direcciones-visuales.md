# Direcciones visuales

Tres caminos distintos de verdad, no tres versiones del mismo. Se muestran juntos en un tablero de Claude Design para escoger mirándolos.

## Cada marca inventa su gramática

Nada de lo que sigue es una plantilla. Cada dirección construye su propia gramática visual a partir del concepto de este abogado: su recurso gráfico, su forma de numerar, su cabecera y su pie, cómo se compone el nombre y cómo es el monograma.

**No uses por defecto** estos recursos, que son la firma de otras marcas: una barra entre las iniciales del monograma, un punto de color junto al nombre, la numeración entre corchetes, una tercera tipografía monoespaciada para datos, la regla de «un solo acento por vista», el nombre dentro de un marco de selección con manijas, un renglón o una regla graduada bajo el nombre. Úsalos solo si salen del concepto de este abogado y puedes explicar por qué.

## Cómo se arman

1. **Parte de las escalas del Bloque 5.** La dirección 1 sigue las escalas tal como las marcó. La 2 se mueve dos puntos hacia el lado opuesto en una o dos escalas. La 3 es la arriesgada: la que el abogado no pidió, pero su concepto permite.
2. **Respeta los gustos y vetos del Bloque 6.** Al menos una dirección usa los colores que le gustan. Ninguna usa los que vetó ni los símbolos que quiere evitar.
3. **Saca el recurso gráfico del concepto.** Pregúntate qué objeto, gesto o forma está dentro de la frase. Por ejemplo: una línea de tiempo con un antes y un después para quien dice que el despido empieza antes de la carta; el margen de un contrato con anotaciones para quien dice que un contrato es una conversación; una cuadrícula de cuentas para quien promete liquidaciones sin misterios. Cada dirección tiene un recurso distinto.
4. **Ponle nombre y una frase** que diga cómo traduce el concepto.

## Qué lleva cada dirección

- Nombre, frase y el recurso gráfico explicado en una línea.
- **Paleta:** fondo, texto, principal, acento y los neutros que necesite. Con HEX y proporción de uso. Cuántas veces aparece el acento lo decide la dirección, y se escribe como regla.
- **Tipografías:** una o dos familias; una tercera solo si el concepto la pide.
- **Logotipo** compuesto con esas tipografías, con un detalle que salga del recurso gráfico.
- **Monograma**, si lo quiere (Bloque 6, pregunta 34), con una forma propia, no un formato común.
- **Cabecera y pie de página** del manual y del membrete: qué información llevan y cómo se ven.
- Dos aplicaciones de muestra con sus textos reales: la portada del manual y una pieza del canal que más usa.

## Color

- Contraste mínimo de 4,5 para texto normal y de 3 para texto grande (pauta WCAG AA). Calcula y escribe la cifra de cada combinación que se vaya a usar.
- Evita las combinaciones que se lean como la marca de una firma, un banco o una entidad pública conocida.
- Gastados en derecho, salvo que el abogado los pida: azul rey con dorado, vinotinto con dorado, verde billete.

## Tipografía

Solo familias con licencia OFL (Google Fonts), con ñ, tildes y ¿¡. Puntos de partida, no un menú cerrado (busca otras si el concepto lo pide):

| Titulares | Texto | Carácter |
|---|---|---|
| Fraunces | Inter | editorial cálido |
| Newsreader | Manrope | prensa contemporánea |
| Libre Caslon Text | IBM Plex Sans | institucional técnico |
| Cormorant Garamond | Work Sans | clásico refinado |
| DM Serif Display | DM Sans | contraste moderno |
| Playfair Display | Source Sans 3 | tradicional legible |
| Literata | Public Sans | sobrio y claro |
| Lora | Nunito Sans | cálido y amable |
| Spectral | Karla | cercano y serio |
| EB Garamond | Lato | clásico accesible |
| Space Grotesk | Inter | contemporáneo sin serif |
| Bricolage Grotesque | Source Serif 4 | expresivo |

Para cada familia, anota la de respaldo que ya trae Word (serif: Georgia o Cambria; sans: Calibri o Aptos). El membrete la necesita.

## Logotipo y monograma

- El logotipo es tipográfico: el nombre bien compuesto vale más que un símbolo genérico. Se dibujan versiones horizontal, apilada y reducida, en positivo y negativo.
- El monograma, si lo hay, nace del recurso gráfico, sirve de avatar y de favicon, y se dibuja como figura (SVG), no como texto suelto.
- Nada de balanzas, mazos, columnas ni escudos, salvo que el abogado los pida después de ver la advertencia.
- Escribe el tamaño mínimo y el área de resguardo de cada uno.

## Tres rutas de logotipo dentro de la dirección escogida

El nombre bien compuesto en una buena fuente sigue viéndose simple: es lo primero que el abogado critica. Por eso, con la dirección escogida y **antes** de empezar el manual, muestra en otra página del mismo tablero tres rutas de logotipo y monograma, y deja que escoja. Si no quiere monograma (pregunta 34), las rutas son solo de logotipo. Si ya tiene marca y le gusta (pregunta 30, respuesta a), no hay rutas.

- **Cada ruta tiene un gesto** que sale del concepto y del recurso gráfico, y se puede contar en una frase. Para que se entienda qué es un gesto, así fueron las tres rutas de una marca cuyo recurso era el renglón de una hoja pautada. Son de esa marca: no las repitas.
  - *Trazo:* la cola de una letra se prolonga y se vuelve el renglón.
  - *Regla:* el nombre se apoya en una regla graduada.
  - *Selección:* el nombre aparece seleccionado, como en un editor de texto.
- **Tres gestos distintos de verdad**, no tres grosores del mismo. Si el recurso de esta marca es una línea de tiempo, un margen anotado o una cuadrícula de cuentas, los gestos salen de ahí.
- **Cada ruta muestra:** logotipo horizontal, monograma, avatar circular y favicon a 32 px, en positivo y negativo, con su frase.
- **Revisa parecidos antes de mostrar.** Si una ruta recuerda a una marca famosa, cámbiala o descártala: unas letras cruzadas por franjas horizontales se leen como IBM.
- **Dibuja las letras como contornos** con `scripts/texto_a_svg.py`, con la tipografía y el tracking del sistema. Si no puedes ejecutarlo, compón el logotipo con texto real en el tablero y deja los contornos para cuando tengas el archivo de la fuente. Guarda la geometría (marco, línea base, recurso) para alinear después el membrete y la web.
- **Monograma con aire:** las letras no tocan el marco ni el recurso. Pruébalo en círculo y a 32 px.
- **Versión reducida:** sin descriptor y con los detalles más gruesos o más grandes, para tamaños pequeños.
- Cuando cambie el logotipo, cámbialo en todo: sistema de diseño, portada, cabecera de las páginas y aplicaciones. Y vuelve a mirar la portada.
