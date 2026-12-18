# Anexo G · Formato de `citas.json`

Lleva las citas textuales y los apoyos de las afirmaciones que salen de providencias (Paso 4, «Afirmaciones»). El script coteja el campo `cita` de cada entrada igual, sea cita o apoyo; `tipo` y `afirma` son para ti y el script los ignora.

```json
[
  {
    "id": "1",
    "tipo": "cita",
    "providencia": "Sentencia de 9-sep-2021, SUJ-025-CE-S2-2021 (1317-2016)",
    "archivo": "05001233300020130114301_2021-09-09.txt",
    "localizador": "Falla, ordinal primero, regla (ii)",
    "cita": "Texto copiado literalmente del cuerpo de la providencia, no de la titulación de la relatoría, de un voto particular ni de una nota al pie."
  },
  {
    "id": "A1",
    "tipo": "apoyo",
    "providencia": "Sentencia de 9-sep-2021, SUJ-025-CE-S2-2021 (1317-2016)",
    "archivo": "05001233300020130114301_2021-09-09.txt",
    "localizador": "Falla, ordinal sexto",
    "afirma": "La frase tuya del informe que este pasaje sostiene, tal como va en entrega.json (por ejemplo, el sentido del fallo).",
    "cita": "Pasaje corto copiado del texto oficial que sostiene esa frase."
  }
]
```

- Numera los apoyos con «A» (A1, A2…) para distinguirlos de las citas en el resultado del script.
- `archivo`: el texto de la providencia en `providencias/`, nombrado por radicado y fecha (`<radicado de 23 dígitos>_<AAAA-MM-DD>.txt`). Si cotejaste en la página (Anexo J), escribe en `archivo` «página oficial» y guarda el resultado del cotejo en `localizador` o en una nota.
- Los apoyos de normas, de la ficha y de páginas de resultados van en `apoyos_otras.json`, con el mismo formato y `archivo` dentro de `otras/` (por ejemplo, `Ley-1437-2011-art-270.txt` o `resultados_1.txt`). Al cotejarlos, solo cuenta que salgan EXACTA: la parte y el «OJO» del script son para providencias.
