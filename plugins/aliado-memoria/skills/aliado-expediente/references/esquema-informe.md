# Esquema de la especificación del informe

El generador scripts/generar_docx.py recibe un JSON con estos campos. Ejemplo completo: ejemplos/ejemplo-sintetico.json.

Campos de portada:
- titulo: título del informe.
- subtitulo: una línea de contexto.
- codigo_asunto: ASU-nnn. Nunca el nombre de las partes.
- fecha_corte: fecha de los documentos leídos, AAAA-MM-DD.
- estado: PASS, CONDITIONAL o BLOCKED.
- reservado: true en todo informe interno.
- responsable: quién revisa el informe.

Bloques, en orden de lectura:
- {"tipo": "h1", "texto": "1. Conclusión"}: encabezado de sección.
- {"tipo": "p", "texto": "..."}: párrafo.
- {"tipo": "lista", "items": ["..."]}: viñetas.
- {"tipo": "numerada", "items": ["..."]}: lista numerada.
- {"tipo": "tabla", "encabezados": ["..."], "filas": [["..."]]}: tabla.
- {"tipo": "aviso", "texto": "..."}: recuadro para advertencias, por ejemplo una conclusión condicionada.
- {"tipo": "salto"}: salto de página.

Orden recomendado de secciones:
1. Conclusión, en una frase, con la alternativa recomendada y la condición.
2. Hechos por grupo (acreditado, informado, controvertido, inferencia), con medio y nivel.
3. Contradicciones entre versiones.
4. Alternativas con costo, plazo y riesgos.
5. Pendientes que cambian la conclusión, con responsable y fecha límite.
6. Control de validación, con cada comprobación y su resultado.
7. Fuentes y límites.
