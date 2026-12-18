# Anexo G · Formato de `citas.json`

Lleva las citas textuales y los apoyos de las afirmaciones que salen de providencias (Paso 4, «Afirmaciones»). El script coteja el campo `cita` de cada entrada igual, sea cita o apoyo; `tipo` y `afirma` son para ti y el script los ignora.

```json
[
  {
    "id": "1",
    "tipo": "cita",
    "providencia": "SC0000-2024",
    "archivo": "SC0000-2024.txt",
    "localizador": "Consideraciones, numeral 3, párrafo 2",
    "cita": "Texto copiado literalmente de la providencia, sin el fragmento destacado de Ojeador."
  },
  {
    "id": "A1",
    "tipo": "apoyo",
    "providencia": "SC0000-2024",
    "archivo": "SC0000-2024.txt",
    "localizador": "Firmas",
    "afirma": "La frase tuya del informe que este pasaje sostiene, tal como va en entrega.json (por ejemplo, quién salva voto).",
    "cita": "Pasaje corto copiado del texto de la providencia que sostiene esa frase."
  }
]
```

- Numera los apoyos con «A» (A1, A2…) para distinguirlos de las citas en el resultado del script.
- Un apoyo de una providencia vale si está entre la línea «Magistrado ponente» y el final de los votos, no en el encabezado de Ojeador, en «Votos separados» ni en la «Ficha técnica» (Paso 4, «Afirmaciones», punto 4).
- Los apoyos de normas y de páginas de resultados van en `apoyos_otras.json`, con el mismo formato y `archivo` dentro de `otras/` (por ejemplo, `Codigo-de-Comercio-art-1058.txt` o `resultados_1.txt`). Al cotejarlos, solo cuenta que salgan EXACTA.

---

