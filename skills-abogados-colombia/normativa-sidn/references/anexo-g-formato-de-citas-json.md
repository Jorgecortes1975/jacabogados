# Anexo G · Formato de `citas.json`

Lleva las citas textuales y los apoyos de las afirmaciones (Paso 4, «Afirmaciones»). El script coteja el campo `cita` de cada entrada igual, sea cita o apoyo; `tipo` y `afirma` son para ti y el script los ignora.

```json
[
  {
    "id": "1",
    "tipo": "cita",
    "fuente": "Ley 1480 de 2011, art. 3, num. 1.3",
    "archivo": "Ley_1480_de_2011.txt",
    "cita": "Texto copiado literalmente del documento, no de la ficha del SIDN."
  },
  {
    "id": "A1",
    "tipo": "apoyo",
    "fuente": "Ley 2439 de 2024, art. 9",
    "archivo": "senado_ley_2439_2024.txt",
    "afirma": "La frase tuya del informe que este pasaje sostiene, tal como va en entrega.json (por ejemplo, desde cuándo rige).",
    "cita": "La presente ley regirá a partir de su publicación"
  }
]
```

`archivo` es el nombre del .txt que dejó `extraer_texto.py` en `textos/`, o el de la página oficial que guardaste ahí como texto (Anexo D). Si existe `<archivo>_ocr.txt`, el cotejo lo usa como respaldo.

- Numera los apoyos con «A» (A1, A2…) para distinguirlos de las citas en el resultado del script.
- La ficha del SIDN no es apoyo: lo que solo está en ella va «según el SIDN».

---

