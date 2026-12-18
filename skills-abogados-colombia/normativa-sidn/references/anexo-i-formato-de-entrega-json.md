# Anexo I · Formato de `entrega.json`

Lo arma `prellenar_entrega.py` (Anexo N); tú completas lo analítico. Todos los campos son opcionales salvo `titulo`; las secciones vacías no se imprimen. En los textos, `**así**` sale en negrilla. Cada frase tuya de `respuesta_corta`, `objeto`, `estado`, `historia`, `notas_uso` y `advertencias` sobre lo que dice o dispone un documento entra solo con su apoyo cotejado (Paso 4, «Afirmaciones»); lo que solo trae la ficha va «según el SIDN».

```json
{
  "titulo": "Derecho del consumo: fundamentos normativos y doctrinarios",
  "subtitulo": "Normas y Libros · SIDN de la Rama Judicial",
  "titulo_corto": "<tema corto para el encabezado>",
  "consulta": [["Pregunta", "..."], ["Catálogos", "Normas y Libros"], ["Periodo", "Sin límite de fechas"], ["Uso", "Concepto"],
               ["Fuente", "SIDN · Sistema Nacional de Bibliotecas Judiciales (sidn.ramajudicial.gov.co), consultado el <fecha>"]],
  "respuesta_titulo": "Síntesis",
  "respuesta_corta": "Tres líneas como máximo.",
  "normas_titulo": "Mapa normativo",
  "normas": [
    {"norma": "Ley 0000 de 0000", "rol": "Núcleo", "expedicion": "dd de mes de aaaa", "publicacion": "D.O. 00000, pág. 0",
     "url_texto": "https://sidn.ramajudicial.gov.co/...pdf", "objeto": "Epígrafe del texto oficial",
     "estado": "Vigencia y cambios confirmados", "verificacion": "Cita exacta"}
  ],
  "citas": [
    {"referencia": "Ley 0000 de 0000, «epígrafe» (D.O. 00.000, dd de mes de aaaa).",
     "textos": [{"cita": "Texto cotejado, sin comillas externas.", "localizador": "Art. 0 · Diario Oficial 00.000, pág. 0"}],
     "nota": "Opcional: frase que conecta la norma con el caso (borrador del abogado)."}
  ],
  "historia": [
    {"norma": "Ley 0000 de 0000", "proyecto": "Proyecto de Ley 000/0000 (C) ... Origen Cámara",
     "etapas": [{"etapa": "Publicación Proyecto Cámara", "gaceta": "Gaceta 000/0000 p. 1-20", "url": "https://...PDF", "enlace": "Coincide"}],
     "nota": "Dónde está la exposición de motivos; enlaces corregidos."}
  ],
  "desarrollo": [{"norma": "Ley 0000 de 0000", "items": [{"tipo": "Reglamenta", "referencia": "Decreto 000 de 0000", "texto": "Reglamenta el art. 0."}], "nota": "..."}],
  "doctrina": [
    {"titulo": "...", "autor": "...", "edicion": "Editorial, año", "signatura": "Signatura 000 X000x 0000",
     "ejemplares": "BELM: disponible", "url_tabla": "https://...pdf", "indice": ["p. 20 · Información en la Ley 1480 del 2011: principio, deber y derecho"]}
  ],
  "doctrina_nota": "Opcional.",
  "notas_uso": [{"titulo": "Régimen general y regímenes especiales", "texto": "..."}],
  "advertencias": ["**Enlaces del SIDN:** ...", "**Vigencia:** ...", "**Afirmaciones:** N con apoyo cotejado; quitadas: ...; según el SIDN: ..."],
  "busqueda": [{"catalogo": "Normas", "filtros": "Tema «consumidor» · Tipo Ley · orden jerárquico", "resultados": "11", "enlace": "https://sidn.ramajudicial.gov.co/Legislacion/BusquedaNormatividades?Filtro=..."}],
  "fuentes": [{"titulo": "Ley 0000 de 0000 en el SIDN", "url": "https://...", "mostrar": "texto corto opcional"}],
  "pie": "Documento de apoyo a la investigación. La decisión de qué citar y cómo argumentar es del abogado. ...",
  "pendientes": []
}
```

---

