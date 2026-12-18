# Anexo G · Formato de `citas.json`

Lleva las citas textuales y los apoyos de las afirmaciones que salen de sentencias (Paso 4, «Afirmaciones»). El script coteja el campo `cita` de cada entrada igual, sea cita o apoyo; `tipo` y `afirma` son para ti y el script los ignora.

```json
[
  {
    "id": "1",
    "tipo": "cita",
    "providencia": "T-391/24",
    "archivo": "T-391-24.txt",
    "localizador": "Consideraciones, fundamento jurídico 43",
    "cita": "Texto copiado literalmente del cuerpo de la sentencia, no de los descriptores de la relatoría, de un voto particular ni de una nota al pie."
  },
  {
    "id": "A1",
    "tipo": "apoyo",
    "providencia": "T-391/24",
    "archivo": "T-391-24.txt",
    "localizador": "Resuelve, numeral segundo",
    "afirma": "La frase tuya del informe que este pasaje sostiene, tal como va en entrega.json (por ejemplo, el sentido del fallo).",
    "cita": "Pasaje corto copiado del texto oficial que sostiene esa frase."
  }
]
```

- Numera los apoyos con «A» (A1, A2…) para distinguirlos de las citas en el resultado del script.
- Los apoyos de normas y de páginas de resultados van en `apoyos_otras.json`, con el mismo formato y `archivo` dentro de `otras/` (por ejemplo, `Ley-2473-2025-art-3.txt` o `resultados_1.txt`). Al cotejarlos, solo cuenta que salgan EXACTA: la parte y el «OJO» del script son para sentencias.
