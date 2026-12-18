# Membrete en Word, sacado del manual

El membrete es la página «Papelería · membrete» del manual pasada a Word, para que el abogado escriba ahí sus memoriales. No se diseña aparte ni sale de una plantilla común: toma del manual terminado el logotipo, el monograma con su forma, el recurso gráfico, los colores, las tipografías y la numeración propia de esa marca.

## Qué copiar del manual a `membrete.json`

| Del manual | En `membrete.json` |
|---|---|
| Papel del Bloque 7 (carta u oficio) | `papel` |
| Ciudad del Bloque 1 | `ciudad` |
| Colores: texto, principal, acento, soporte, un gris para datos (`tenue`) y uno para líneas (`linea`) | `colores` |
| Tipografías de titulares y texto (y de datos, solo si el manual tiene una tercera), con su respaldo de Word | `fuentes` |
| Logotipo: nombre, descriptor, separador (solo si el logotipo lo tiene) y una línea secundaria | `encabezado` |
| Monograma: el PNG guardado en la página de papelería | `monograma.imagen` |
| Recurso gráfico del encabezado o del pie: el PNG guardado en la página de papelería | `recurso` |
| Cómo numera la marca las secciones: `numero` (1.), `romano` (I.), `corchetes` ([01]) o `ninguna` | `numeracion` |
| Datos que autorizó para el membrete (Bloque 9, pregunta 45) y cómo numera las páginas | `pie` |
| Nombre, cargo y tarjeta profesional | `firma` |

```json
{
  "papel": "carta",
  "ciudad": "Medellín",
  "colores": { "texto": "1B1F24", "principal": "1B1F24", "acento": "C2552D", "soporte": "F1EDE6", "tenue": "5E6670", "linea": "CFCAC0" },
  "fuentes": {
    "titulares": { "nombre": "Fraunces", "respaldo": "Georgia", "archivo": "fuentes/Fraunces-Regular.ttf" },
    "texto": { "nombre": "Inter", "respaldo": "Calibri", "archivo": "fuentes/Inter-Regular.ttf" }
  },
  "encabezado": { "marca": "Laura Gómez", "descriptor": "Abogada laboral", "linea_secundaria": "Liquidaciones · Despidos · Seguridad social" },
  "monograma": { "imagen": "manual/monograma.png", "ancho_cm": 1.75 },
  "recurso": { "imagen": "manual/recurso-membrete.png", "donde": "encabezado", "alto_cm": 0.4 },
  "numeracion": "numero",
  "pie": { "datos": ["laura@correo.com", "lauragomez.co", "Medellín"], "paginacion": "n / N" },
  "firma": { "nombre": "Laura Gómez Restrepo", "cargo": "Abogada", "tarjeta_profesional": "T.P. 000.000 del C. S. de la J." }
}
```

- `recurso.donde`: `encabezado`, `pie` o `los dos`. Sin recurso, va una línea fina.
- `pie.paginacion`: `n / N` o `Página n de N`.
- Sin `monograma.imagen`, el generador pone el monograma como texto en un cuadro y lo avisa: es la salida de emergencia, no la buena.

## Las imágenes

El monograma y el recurso gráfico se guardan como SVG en la página de papelería del manual (Paso 4). El membrete necesita PNG:
- Si tu entorno tiene una forma de convertir SVG a PNG (por ejemplo `rsvg-convert`, `cairosvg` o un navegador sin ventana), conviértelos: monograma de 600 × 600 px con fondo transparente; recurso de 2400 px de ancho.
- Si no, pídele al abogado que exporte esas dos piezas desde Claude Design como imagen y te las suba.

## Las tipografías

Para que el membrete se vea igual en cualquier computador, el generador **incrusta** las tipografías que tengan `archivo` (.ttf). Si tu entorno puede descargarlas de Google Fonts, hazlo; si no, pídele al abogado que las descargue y te las suba. Sin archivo, usa la de respaldo y lo avisa: dile cuál instalar.

## Qué hace el generador

- Primera página: logotipo, línea secundaria, monograma y, debajo, el recurso gráfico (o una línea fina).
- Páginas siguientes: logotipo pequeño y una línea fina.
- Pie: solo los datos que existen. La tarjeta profesional no se repite si ya va en la firma.
- Estilos en la galería de Word: «Cuerpo», «Sección», «Etiqueta» y «Cita».
- Un memorial de muestra que el abogado reemplaza.

## Revisa antes de entregar

Si puedes, conviértelo a PDF (`soffice --headless --convert-to pdf`) y mira la página: el monograma con su forma, el recurso gráfico en su lugar, nada encima de la línea del encabezado y la muestra en una sola página. Ponlo al lado de la página de papelería del manual: tiene que reconocerse como la misma marca.
