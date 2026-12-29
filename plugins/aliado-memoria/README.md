# aliado-memoria

Plugin de ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S. Organiza la memoria del despacho, ubica documentos por asunto, aplica un protocolo de confianza a las salidas y ofrece un método avanzado para analizar, investigar, argumentar, redactar, validar y producir contenido de alto valor.

## Instalación

En Claude Code (2.1.275 o posterior):

```
/plugin install aliado-memoria --marketplace Jorgecortes1975/jacabogados
```

Verificación: `claude plugin validate plugins/aliado-memoria` debe terminar con "Validation passed".

## Skills de memoria y organización

| Skill | Para qué sirve |
|---|---|
| aliado-memoria | Lee y propone las memorias DESPACHO, CLIENTE y ASUNTO |
| aliado-indice | Ubica y ordena documentos de un asunto o de un contenido |
| aliado-confianza | Entrega salidas con nivel de certeza A a D y estructura tipo sentencia |

## Skills de método

Cada skill busca primero la skill existente del ecosistema y añade la capa de ALIADO (memoria, niveles A a D y compuerta de salida). No duplica métodos.


| Skill | Para qué sirve |
|---|---|
| aliado-analisis | Análisis con IRAC, CREAC o CRAC, cuestiones, hechos por grupo y matriz de decisión |
| aliado-investigacion | Jerarquía de fuentes, matriz de fuentes y línea jurisprudencial (ratio y obiter) |
| aliado-argumentacion | Modelo de Toulmin, steelman de la contraparte y pre-mortem |
| aliado-redaccion | Concepto, memorando, informe al cliente y nota de decisión con firmeza calibrada |
| aliado-validacion | Compuerta PASS, CONDITIONAL o BLOCKED para cualquier salida |
| aliado-contenido | Piezas de contenido público con gancho, argumento y control de publicidad |
| aliado-prompts | Diez prompts listos para copiar: pensar, decidir, planear, aprender y analizar |

## Comandos

| Comando | Argumento | Qué hace |
|---|---|---|
| /aliado-analizar | codigo | Analiza un asunto y valida la salida |
| /aliado-investigar | pregunta | Investiga una cuestión con matriz de fuentes |
| /aliado-argumentar | codigo | Construye y prueba la tesis de un asunto |
| /aliado-redactar | tipo, codigo | Redacta un concepto, memorando, informe o nota |
| /aliado-validar | texto | Valida un texto con el estado PASS, CONDITIONAL o BLOCKED |
| /aliado-generar-contenido | canal, tema | Genera una pieza de contenido público |
| /aliado-decidir | codigo, pregunta, fuente | Consolida el expediente y genera un memorando de decisión en Word |

## Flujo recomendado

1. Analizar o investigar, con la memoria del asunto o del tema.
2. Argumentar la tesis principal y sus subsidiarias.
3. Redactar el texto con la firmeza de su nivel de certeza.
4. Validar. Solo una salida con estado PASS pasa a revisión del abogado responsable.

## Generación de Word

scripts/generar_docx.py recibe una especificación JSON y produce el .docx. Ejemplo sintético: ejemplos/ejemplo-sintetico.json. Requiere python-docx.

```
python3 scripts/generar_docx.py ejemplos/ejemplo-sintetico.json salida.docx
```

Pruebas del generador y de la regla de estado (21 pruebas):

```
python3 scripts/test_estado.py
```

## Archivos de integración

1. registro/ecosistema.md: mapa de los skills del ecosistema por función y por su relación con la memoria.
2. integracion/bloque-contexto.md: bloque para pegar al inicio de cada skill vecino de investigación, análisis, extracción, revisión y contenido.

## Límites

1. No cruza información entre clientes ni asuntos.
2. No guarda datos personales ni radicados completos.
3. No cita normas ni sentencias sin fuente oficial. Lo no verificado queda como nivel D.
4. No registra nada sin aprobación del abogado.
5. La memoria no entra en escritos, correos al cliente, informes ni simulaciones de contraparte o tribunal.
6. Ninguna salida sustituye la revisión del abogado responsable.
7. No calcula plazos. Los plazos viven en el skill de vencimientos.

## Estado

Versión 0.8.0. Nunca probado con un expediente real. Todos los skills están sin probar con un caso real. Nombre institucional unificado en el plugin: ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S. Pendiente el almacén de memorias y la conexión con el expediente.
