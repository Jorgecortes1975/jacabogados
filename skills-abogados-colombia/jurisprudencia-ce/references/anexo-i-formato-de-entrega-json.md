# Anexo I · Formato de `entrega.json`

Mismo contenido que la entrega en el chat. Cada frase tuya sobre lo que dice, decide o trata una providencia o una norma (respuesta corta, regla, sentido, línea, notas, lo descartado) entra aquí solo con su apoyo cotejado (Paso 4, «Afirmaciones»). Todos los campos son opcionales salvo `titulo`; las secciones vacías no se imprimen. En los textos, `**así**` sale en negrilla. En cada providencia, `providencia` lleva el tipo y la fecha (y la identificación de unificación, si la tiene) y `radicado` el radicado, el número interno y la Sala.

```json
{
  "titulo": "Jurisprudencia del Consejo de Estado sobre <tema>",
  "subtitulo": "Sección <…> · <periodo> · <enfoque>",
  "titulo_corto": "<tema>",
  "consulta": [
    ["Problema jurídico", "..."], ["Tipo de providencia", "Sentencias y sentencias de unificación"], ["Sección", "Segunda"],
    ["Periodo", "dd/mm/aaaa a dd/mm/aaaa"], ["Uso", "..."],
    ["Fuente", "Relatoría del Consejo de Estado: Mi Relatoría (samai.consejodeestado.gov.co) y buscador tradicional (servicios.consejodeestado.gov.co/WebRelatoria), consultados el <fecha>"]
  ],
  "respuesta_corta": "Tres líneas como máximo.",
  "providencias": [
    {"providencia": "Sentencia de unificación SUJ-025-CE-S2-2021", "radicado": "rad. 05001-23-33-000-2013-01143-01 (1317-2016) · Sección Segunda", "fecha": "09/09/2021",
     "ponente": "no visible en la providencia", "regla": "Una o dos frases.", "sentido": "Unifica; modifica; confirma en lo demás. SV parcial Carmelo Perdomo Cuéter; AV William Hernández Gómez y Sandra Lisset Ibarra Velez (tabla de firmas).", "verificacion": "Cita exacta"}
  ],
  "providencias_nota": "Opcional.",
  "linea": [
    {"etiqueta": "Hitos citados (no leídos)", "texto": "..."},
    {"etiqueta": "2021 · SUJ-025-CE-S2-2021 · Unifica", "texto": "qué aporta."}
  ],
  "linea_nota": "Qué postura puede presentarse como reiterada o unificada, y en qué Sección.",
  "citas": [
    {"referencia": "Consejo de Estado, Sala de lo Contencioso Administrativo, Sección Segunda, sentencia de unificación de 9 de septiembre de 2021, SUJ-025-CE-S2-2021, rad. 05001-23-33-000-2013-01143-01 (1317-2016).",
     "textos": [{"cita": "Texto cotejado, sin comillas externas.", "localizador": "Falla, ordinal primero, regla (ii)"}],
     "nota": "Opcional: frase que conecta la regla con el caso. Sin el rótulo «Borrador del abogado:», que lo pone el Word."}
  ],
  "notas_uso": [{"titulo": "Tensión entre subsecciones", "texto": "..."}],
  "advertencias": ["**Búsqueda:** ...", "**Corpus:** ...", "**Cotejo de citas:** ...", "**Afirmaciones:** N con apoyo cotejado; quitadas o no verificadas: ...", "**Vigencia:** ...", "**Lo que quedó por fuera:** rad. xxxxx (interno): «tema copiado de la tarjeta»; ..."],
  "busqueda": [["Mi Relatoría · Extracto: «\"solución de continuidad\"»", "Unificación", "6 providencias"]],
  "busqueda_nota": "Opcional.",
  "fuentes": [{"titulo": "SUJ-025-CE-S2-2021, enlace permanente de SAMAI", "url": "https://samaicore.consejodeestado.gov.co/api/DescargarProvidenciaPublica/1100103/<radicado>/<certificado>/2"}],
  "pie": "Documento de apoyo a la investigación. La decisión de qué citar y cómo argumentar es del abogado. Citas cotejadas contra el texto oficial publicado por la relatoría del Consejo de Estado el <fecha>."
}
```
