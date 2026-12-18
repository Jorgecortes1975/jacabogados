# Anexo I · Formato de `entrega.json`

Mismo contenido que la entrega en el chat. Cada frase tuya sobre lo que dice, decide o trata una sentencia o una norma (respuesta corta, regla, sentido, línea, notas, lo descartado) entra aquí solo con su apoyo cotejado (Paso 4, «Afirmaciones»). Todos los campos son opcionales salvo `titulo`; las secciones vacías no se imprimen. En los textos, `**así**` sale en negrilla. En cada sentencia, `radicado` lleva el expediente y la Sala.

```json
{
  "titulo": "Jurisprudencia de la Corte Constitucional sobre <tema>",
  "subtitulo": "Sentencias C, SU y T · 1992-2026 · <enfoque>",
  "titulo_corto": "<tema>",
  "consulta": [
    ["Problema jurídico", "..."], ["Tipo de providencia", "C, SU y T"], ["Periodo", "dd/mm/aaaa a dd/mm/aaaa"],
    ["Uso", "..."], ["Fuente", "Buscador de Jurisprudencia de la relatoría de la Corte Constitucional (corteconstitucional.gov.co/relatoria), consultado el <fecha>"]
  ],
  "respuesta_corta": "Tres líneas como máximo.",
  "providencias": [
    {"providencia": "T-391/24", "radicado": "exp. T-9.350.590 · Sala Quinta de Revisión", "fecha": "18/09/2024",
     "ponente": "Antonio José Lizarazo Ocampo", "regla": "Una o dos frases.", "sentido": "Confirma; improcedente. SV Jorge Enrique Ibáñez Najar.", "verificacion": "Cita exacta"}
  ],
  "providencias_nota": "Opcional.",
  "linea": [
    {"etiqueta": "Hitos citados (no leídos)", "texto": "..."},
    {"etiqueta": "2024 · C-408/24 · Hito", "texto": "qué aporta."}
  ],
  "linea_nota": "Qué postura puede presentarse como reiterada o unificada.",
  "citas": [
    {"referencia": "Corte Constitucional, Sentencia T-391 de 2024, M.P. Antonio José Lizarazo Ocampo, Sala Quinta de Revisión, exp. T-9.350.590.",
     "textos": [{"cita": "Texto cotejado, sin comillas externas.", "localizador": "Consideraciones, fundamento jurídico 43"}],
     "nota": "Opcional: frase que conecta la regla con el caso. Sin el rótulo «Borrador del abogado:», que lo pone el Word."}
  ],
  "notas_uso": [{"titulo": "Tensión para la tutela", "texto": "..."}],
  "advertencias": ["**Búsqueda:** ...", "**Cotejo de citas:** ...", "**Afirmaciones:** N con apoyo cotejado; quitadas o no verificadas: ...", "**Vigencia:** ...", "**Lo que quedó por fuera:** T-xxx/aa: «tema copiado de la tarjeta»; ..."],
  "busqueda": [["Temas: «\"animales de compañía\"»", "1992-01-01 a 2026-12-03", "7 providencias"]],
  "busqueda_nota": "Opcional.",
  "fuentes": [{"titulo": "T-391/24, texto oficial", "url": "https://www.corteconstitucional.gov.co/relatoria/2024/T-391-24.htm"}],
  "pie": "Documento de apoyo a la investigación. La decisión de qué citar y cómo argumentar es del abogado. Citas cotejadas contra el texto oficial publicado por la relatoría de la Corte Constitucional el <fecha>."
}
```
