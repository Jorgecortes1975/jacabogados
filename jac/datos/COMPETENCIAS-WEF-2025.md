# Competencias del Foro Económico Mundial aplicadas al ecosistema JAC

Fuente: World Economic Forum, The Future of Jobs Report 2025, capítulo 3 "Skills outlook"
(https://www.weforum.org/publications/the-future-of-jobs-report-2025/3-skills-outlook), consultado el 2026-12-20.

Alcance: el marco del WEF describe competencias de personas en el trabajo. No es un
estándar de calidad jurídica. Las reglas de rigor, verificación y citas siguen siendo las de
`.specify/memory/constitution.md`. Este documento solo indica qué competencias apoyar en el
ecosistema y dónde hay brechas.

## Mapa de competencias

| Competencia WEF 2025 | Aplicación en el despacho | Componente existente | Estado |
|---|---|---|---|
| Pensamiento analítico (top core, 7 de 10 empresas) | Verificar citas, razonar el problema jurídico | Constitución I y II; `jac/datos/JAC-GAUNTLET-ELITE.md`; `bin/jac prueba` | Cubierta; falta medir con casos reales |
| Resiliencia, flexibilidad y agilidad (core, en aumento) | Seguir trabajando cuando una fuente cae | Estado PENDIENTE en el CLI; alternativa Croma en `jac/datos/FUENTES-CROMA.md` | Parcial; alternativas probadas en vivo, bloqueos de red sin resolver |
| Liderazgo e influencia social (core, en aumento) | Aprobación del abogado responsable antes de entregar | Regla en CLAUDE.md y en las preferencias del usuario | Parcial; sin flujo de aprobación en el código |
| Pensamiento creativo (core, en aumento) | Estrategia, alegatos, redacción | Skills `redaccion-escritos`, `estrategia-multiagente-col` | Cubierta |
| Motivación y autoconciencia (core) | Competencia de cada persona del equipo | Fuera del alcance técnico | No aplica al sistema |
| Alfabetización tecnológica (core y en aumento) | Saber qué hace y qué no hace la IA y las herramientas | CLAUDE.md (garantías y alcance); `AGENTE-JAC.md` | Parcial; falta guía de uso y límites para el equipo |
| Empatía y escucha activa (core) | Atender al cliente y entender su situación | Skill `comunicaciones-clientes` (forma de la comunicación) | Parcial; la escucha no está cubierta |
| Curiosidad y aprendizaje continuo (core, en aumento) | Mantener al día normas y jurisprudencia | Catálogo local de 13 normas; `normas_col` | Brecha: Ley 2502 de 2025 pendiente; catálogo sin revisión periódica |
| Gestión de talento (core, en aumento) | Formación del equipo | Ninguno en el repositorio | Brecha; plan de formación fuera del sistema |
| Orientación al servicio y al cliente (core) | Plazos, avisos y comunicación oportuna | Skill `comunicaciones-clientes`; Olivia y Custodio para plazos | Parcial |
| Inteligencia artificial y big data (en aumento, el más rápido) | El propio sistema JAC | Agente y CLI | Parcial; sin métricas de precisión |
| Redes y ciberseguridad (en aumento, no es core para la mayoría) | Confidencialidad de expedientes y datos de clientes | 0 menciones de seguridad de la información; "confidencial" en 10 archivos sin política propia; Ley 1581 de 2012 en 11 archivos | Brecha alta |
| Sostenibilidad ambiental (en aumento) | No aplica al ejercicio jurídico del despacho | Ninguno | No aplica |

## Brechas priorizadas

1. Crítica: confidencialidad y seguridad de la información de expedientes. No existe política ni
   skill. Se propone una spec con `/speckit-specify` antes de crear nada, según la constitución.
2. Alta: uso de IA con límites visibles para el equipo. Falta una guía de uso que repita las
   garantías y el alcance reales del sistema.
3. Alta: normativa al día. La Ley 2502 de 2025 sigue sin confirmar; la Ley 2213 de 2022 sí está
   confirmada en Función Pública (fecha de expedición 2022-06-13; sin fecha de vigencia registrada).
4. Media: flujo de aprobación del abogado responsable antes de entregar un documento.
5. Media: escucha activa y gestión de talento. Son competencias del equipo; el sistema solo
   puede documentarlas.

## Cómo se verifican estas afirmaciones

- Las brechas se determinaron con búsquedas en el repositorio (conteos por tema) al 2026-12-20.
- La Ley 2213 de 2022 se consultó con `funcion_publica_norms_search` (Croma).
- La Ley 2502 de 2025 no aparece en ese índice. Eso no prueba que no exista: queda PENDIENTE.
