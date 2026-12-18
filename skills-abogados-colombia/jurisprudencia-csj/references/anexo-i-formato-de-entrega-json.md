# Anexo I · Formato de `entrega.json`

Mismo contenido que la entrega en el chat. Todos los campos son opcionales salvo `titulo`; las secciones vacías no se imprimen. En los textos, `**así**` sale en negrilla. Cada frase tuya de `respuesta_corta`, `regla`, `sentido`, `linea`, `notas_uso` y `advertencias` sobre lo que dice una providencia o una norma entra solo con su apoyo cotejado (Paso 4, «Afirmaciones»).

```json
{
  "titulo": "Jurisprudencia reciente de la Corte Suprema sobre <tema>",
  "subtitulo": "Sala de Casación Civil · Sentencias 2021-2026 · <enfoque>",
  "titulo_corto": "<tema> (2021-2026)",
  "consulta": [
    ["Problema jurídico", "..."], ["Sala", "..."], ["Periodo", "dd/mm/aaaa a dd/mm/aaaa"],
    ["Uso", "..."], ["Fuente", "Ojeador (ojeador.cortesuprema.gov.co), consultado el <fecha>"]
  ],
  "respuesta_corta": "Tres líneas como máximo.",
  "providencias": [
    {"providencia": "SC0000-2024", "radicado": "11001-31-03-000-0000-00000-01", "fecha": "dd/mm/aaaa",
     "ponente": "Nombre", "regla": "Una o dos frases.", "sentido": "No casa. Aclara voto ...", "verificacion": "Cita exacta"}
  ],
  "providencias_nota": "Opcional.",
  "linea": [
    {"etiqueta": "Hitos citados (no leídos)", "texto": "..."},
    {"etiqueta": "2024 · SC0000 · Reitera", "texto": "qué aporta."}
  ],
  "linea_nota": "Qué postura puede presentarse como reiterada.",
  "citas": [
    {"referencia": "Corte Suprema de Justicia, Sala de Casación Civil, sentencia SC0000-2024 de <fecha>, rad. <radicado>, M.P. <ponente>.",
     "textos": [{"cita": "Texto cotejado, sin comillas externas.", "localizador": "Consideraciones, num. 3"}],
     "nota": "Opcional: frase que conecta la regla con el caso (borrador del abogado)."}
  ],
  "notas_uso": [{"titulo": "Tensión para el concepto", "texto": "..."}],
  "advertencias": ["**Fechas:** ...", "**Cotejo de citas:** ...", "**Afirmaciones:** N con apoyo cotejado; quitadas o no verificadas: ...", "**Lo que quedó por fuera:** SC0000-2023 (Decisión: ...; Temas: ...), una por una."],
  "busqueda": [["«formulación 1»", "Sala Civil · Sentencia · desde dd/mm/aaaa", "N providencias"]],
  "busqueda_nota": "Opcional (p. ej., guardadas en Guardados de Ojeador).",
  "fuentes": [{"titulo": "SC0000-2024 en Ojeador", "url": "https://ojeador.cortesuprema.gov.co/caso/SC0000-2024"}],
  "pie": "Documento de apoyo a la investigación. La decisión de qué citar y cómo argumentar es del abogado. Citas cotejadas contra el texto oficial publicado en Ojeador el <fecha>."
}
```

---

