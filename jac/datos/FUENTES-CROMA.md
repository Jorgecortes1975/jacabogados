# Fuentes desbloqueadas vía Croma (verificado en vivo el 2026-12-20)

El proxy de este entorno bloquea los dominios oficiales (corteconstitucional.gov.co,
datos.gov.co, ramajudicial, samai, funcionpublica.gov.co). Con el conector Croma, que
sí está disponible en la sesión, las mismas fuentes pueden consultarse. Croma es un
agregador: cada resultado trae `as_of` (fecha de su copia) y el enlace oficial.

## Mapa de cobertura

| Fuente | Herramienta Croma | Estado probado |
|---|---|---|
| Corte Constitucional | `corte_constitucional_rulings_search`, `corte_constitucional_ruling` | Funciona: búsqueda y texto completo |
| Función Pública (normas) | `funcion_publica_norms_search` | Funciona: Ley 1437 de 2011 (consistente con `normas_col`) |
| Consejo de Estado | `consejo_estado_rulings_search` | Funciona: sentencias y autos con viewer_url |
| Corte Suprema de Justicia | `corte_suprema_rulings_search` | Funciona: tutelas y casación, con número y enlace oficial |
| SAMAI / Consejo de Estado (2021+) | `samai_rulings_search` | Sin probar en esta sesión |
| Rama Judicial (procesos) | `rama_judicial_cases_by_entity`, `rama_judicial_cases_by_radicado` | Responde en vivo; requiere nombre específico |
| Supersociedades (conceptos y sentencias) | `supersociedades_relatoria_documents_search` | Funciona: conceptos y sentencias 2025-2026 |
| Diario Oficial | `imprenta_diarios_search` | Solo lista ediciones por número y fecha; no entrega texto |
| DIAN (doctrina) | `dian_doctrina_search` | Temporalmente no disponible al probar; reintentar |
| Congreso de la República | ninguna | Sin cobertura; queda PENDIENTE |

## Reglas anti-alucinación para citar

1. Una cita solo es VERIFICADA si una herramienta devolvió su número, fecha y enlace
   (`official_url`, `viewer_url`, `source_document_url`) en esta sesión.
2. No construir URLs a mano. Se usan únicamente los campos que devuelve la herramienta.
3. Para citar un texto literal, leerlo con la herramienta de texto completo
   (`corte_constitucional_ruling`, `document` en Supersociedades, `document_url` en
   Consejo de Estado) y copiarlo tal cual. Un fragmento de búsqueda no basta.
4. Existir no es estar vigente. Para vigencia de normas, el campo `effective_at` y
   las modificaciones deben confirmarse en el texto vigente; si no, queda
   VIGENCIA_NO_DETERMINADA.
5. Si una herramienta falla o devuelve vacío, la cita queda PENDIENTE DE VERIFICACIÓN.
   Vacío no prueba que la providencia no exista.
6. Croma es un tercero: informar siempre `as_of` y la fuente oficial, y que la
   verificación final corresponde al abogado responsable.
