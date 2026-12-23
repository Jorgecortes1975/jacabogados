# JAC - Abogados Asociados | Sistema MCP Jurídico Especializado

> **Sistema autónomo de consulta jurídica colombiana con verificación de datos en fuentes oficiales**

## 🎯 Visión General

Estado real del sistema (verificado en el repositorio):
- Registra 9 fuentes oficiales colombianas, pero solo tiene conector local para la Corte Constitucional (metadatos y relatoría) y un catálogo de 13 normas que confirma existencia, no vigencia ni texto.
- El agente automatizado es un prototipo: los comandos de análisis y reporte requieren el agente Claude y no producen una investigación autónoma completa.
- La verificación se limita a las fuentes con conector real. Una cita sin confirmación queda PENDIENTE DE VERIFICACIÓN, nunca verificada.
- El diseño busca no declarar verificada una cita que ninguna fuente confirmó. Ese comportamiento no está medido con casos reales; ver la sección de garantías.
- No hay jurisprudencia ni normas "actualizadas" en el sentido de vigencia comprobada: el sistema no determina vigencia.

---

## 🚀 INICIO RÁPIDO: Activar Agente Jurídico

```bash
# Activar agente jurídico especializado
node agente-juridico-especializado.js activar

# Ver fuentes integradas
node agente-juridico-especializado.js fuentes

# Ver ejemplos de consultas
node agente-juridico-especializado.js help
```

---

## 📚 Agente Jurídico Especializado

### ¿Qué es?

Un prototipo de agente que busca jurisprudencia y normas en fuentes oficiales colombianas. Solo algunas tienen conector local; el resto queda pendiente de verificación.

### Capacidades

1. **Búsqueda de Jurisprudencia**
   - Sentencias de la Corte Constitucional: con conector local (existencia y metadatos)
   - Corte Suprema y Consejo de Estado: sin conector local; solo con el conector Croma, y el agente no las consulta por defecto

2. **Consulta de Normas**
   - Catálogo de 13 normas: existencia y fecha, nunca vigencia ni texto
   - SUIN: sin conector local (sustituido por el catálogo)

3. **Análisis de Casos**
   - Requiere al agente Claude; el comando local no compara el caso con jurisprudencia verificada

4. **Verificación de Datos**
   - Contrasta una cita solo con las fuentes con conector real; lo demás queda pendiente
   - Su alcance es limitado: no verifica hechos, pruebas, términos ni cálculos

5. **Generación de Reportes**
   - Requiere al agente Claude; el resultado debe ser revisado por el abogado responsable

### Fuentes registradas (9 instituciones; con conector local solo las marcadas)

| Fuente | Contenido | Conector local (estado real, verificado 2026-10-12) |
|--------|-----------|--------|
| **Corte Constitucional** | Jurisprudencia, sentencias | SÍ: Socrata (metadatos) y relatoría (existencia), con tolerancia a fuentes caídas |
| **Normas (Función Pública, Gestor Normativo)** | Leyes y decretos | PARCIAL: catálogo de 13 normas; existencia y fecha, nunca vigencia |
| **Rama Judicial (relatoría unificada)** y **SAMAI** | Jurisprudencia y procesos | SOLO DIAGNÓSTICO: comprueban disponibilidad; la búsqueda no está automatizada |
| **Consejo de Estado** | Jurisprudencia | NO local; el agente no la consulta por defecto (el conector Croma, si está conectado, sí puede consultarla) |
| **Corte Suprema de Justicia** | Jurisprudencia | NO local; el agente no la consulta por defecto (el conector Croma, si está conectado, sí puede consultarla) |
| **Diario Oficial** | Decretos, resoluciones | NO |
| **SUIN** | Leyes, decretos | NO (sustituido por el catálogo de normas) |
| **Congreso de la República** | Proyectos de ley, leyes | NO |
| **Superintendencia de Sociedades** | Circulares, resoluciones | NO |
| **DIAN** | Normas tributarias, conceptos | NO |

Las fuentes sin conector local figuran en la configuración como referencia; no se consultan automáticamente. Lo que no tiene conector queda **pendiente de verificación**, nunca "verificado".

---

## 💻 Comandos de Consulta

### Sintaxis General

```bash
node agente-juridico-especializado.js consulta <tipo> "<pregunta>"
```

### Tipos de Consulta

> Estado real: `jurisprudencia`, `norma`, `verificar` y `validar-escrito` ejecutan consultas reales (Corte Constitucional y catálogo de normas). `analisis` y `reporte` requieren el agente (Claude): use `bin/jac consulta "<entrada>"` o `/jac-legal-os:jac-agente`. Los resultados descritos como "Retorna" más abajo son el objetivo de diseño, no lo que cada comando imprime hoy. Cualquier resultado debe revisarlo el abogado responsable antes de usarse.

#### 1. **Jurisprudencia** - Buscar sentencias oficiales

```bash
node agente-juridico-especializado.js consulta jurisprudencia \
  "despido sin justa causa sentencias corte suprema"
```

**Retorna:**
- Sentencias de Corte Constitucional
- Decisiones de Corte Suprema
- Precedentes del Consejo de Estado
- Análisis de jurisprudencia

#### 2. **Norma** - Buscar leyes, decretos, resoluciones

```bash
node agente-juridico-especializado.js consulta norma \
  "código sustantivo del trabajo artículos 1 a 30"
```

**Retorna:**
- Texto normativo vigente
- Modificaciones posteriores
- Normas relacionadas
- Fuente oficial

#### 3. **Análisis** - Analizar caso contra jurisprudencia

```bash
node agente-juridico-especializado.js consulta analisis \
  "Mi cliente fue despedido sin justa causa. ¿Qué dice la jurisprudencia?"
```

**Retorna:**
- Jurisprudencia aplicable
- Precedentes relevantes
- Análisis caso a caso
- Recomendaciones legales

#### 4. **Verificar** - Verificar información legal

```bash
node agente-juridico-especializado.js consulta verificar \
  "El salario mínimo en Colombia es $1.600.000"
```

**Retorna:**
- Verificación contra fuentes oficiales
- Estado actual de la norma
- Fuentes que lo confirman
- Validez de la información

#### 5. **Reporte** - Generar reporte jurídico completo

```bash
node agente-juridico-especializado.js consulta reporte \
  "Análisis completo sobre derechos de trabajadores en Colombia"
```

**Retorna:**
- Reporte estructurado
- Jurisprudencia relevante
- Normativa aplicable
- Citas verificables
- Análisis profesional

---

## 🛡️ Garantías de diseño y su alcance real

### Qué se pretende garantizar (comprobable con las pruebas del repositorio; no medido con casos reales)

- No se declara **verificada** una cita que ninguna fuente confirmó.
- Una fuente caída deja la cita **pendiente**; nunca se presume que no existe.
- Una norma ausente del catálogo queda **pendiente**: su ausencia no prueba que no exista.
- Existir no es estar vigente: el sistema **no determina vigencia** de normas ni el texto de artículos.
- Cada ejecución informa qué fuentes respondieron y cuáles no.

### Qué NO se garantiza

- Verificación de hechos, pruebas, términos ni cálculos.
- Cobertura de Consejo de Estado, Corte Suprema, Diario Oficial, SUIN, Congreso, Supersociedades ni DIAN sin conector local.
- Validación cruzada en todos los casos: solo cuando hay más de una fuente con conector (Corte Constitucional).
- PASS_AUTOMATICO no equivale a PASS del protocolo; el abogado responsable es el último filtro.

Comprobación: `bin/jac prueba` (escrito sintético con 8 errores sembrados) y `bin/jac doctor --red`.

---

## 📋 Sistema de Transportes MCP

### Configuración de Transportes

Los transportes se almacenan en `mcp-config.json` y se gestionan mediante el CLI `claude-mcp-transport.js`.

### Uso del Comando CLI

```bash
# Agregar un nuevo transporte
node claude-mcp-transport.js add --transport stdio --name "legal-search" --command "node server.js"

# Listar transportes activos
node claude-mcp-transport.js list

# Activar un transporte
node claude-mcp-transport.js activate legal-search

# Eliminar un transporte
node claude-mcp-transport.js remove legal-search
```

### Tipos de Transporte Soportados

#### 1. **stdio** (Entrada/Salida Estándar)
Comunicación directa con procesos locales.

#### 2. **sse** (Server-Sent Events)
Conexiones persistentes bidireccionales para servidores remotos.

#### 3. **http** (HTTP/HTTPS)
Transporte REST para APIs legales.

---

## 🔧 Configuración Avanzada

### Estructura de Configuración

```json
{
  "version": "1.0",
  "transports": {
    "corte-constitucional": {
      "type": "http",
      "url": "https://www.corteconstitucional.gov.co",
      "api": "https://www.corteconstitucional.gov.co/wp-json/wp/v2",
      "fuente": "Corte Constitucional de Colombia",
      "contenido": ["jurisprudencia", "sentencias", "auto-acordos"],
      "enabled": true,
      "oficial": true
    }
  },
  "agents": {
    "juridico-especializado": {
      "nombre": "Agente Jurídico Especializado JAC",
      "tipo": "investigador-juridico-automatizado",
      "funciones": ["búsqueda-jurisprudencia", "consulta-normas", ...],
      "verificacionDatos": {
        "enabled": true,
        "requiereMultiplesFuentes": true,
        "validarContraOficial": true
      }
    }
  }
}
```

---

## 🛡️ Protocolo JAC Gauntlet Elite (control de calidad jurídico)

Para encargos jurídicos de importancia (demandas, tutelas, recursos, poderes, contratos, conceptos, liquidaciones), aplicar `jac/datos/JAC-GAUNTLET-ELITE.md`: delimitar el asunto (Matter Lock, fecha de referencia, inventario documental), producir, someter a revisión adversarial, corregir, revalidar y entregar con control final (estado BLOCKED, CONDITIONAL o PASS, rondas reales y pendientes). No inventar normas, sentencias ni datos; lo no verificable se marca PENDIENTE DE VERIFICACIÓN.

Comando único y plugin (`AGENTE-JAC.md`): `bin/jac consulta "<entrada>"`, `bin/jac prueba`, `bin/jac empaquetar`. Controles automáticos reproducibles (no sustituyen la revisión del abogado):

```bash
python3 -m gauntlet_jac validar-escrito escrito.docx --radicado <radicado> [--previo ronda1.json --json ronda2.json]
python3 -m gauntlet_jac inventario ./expediente
python3 -m normas_col consultar "Ley 1437 de 2011"   # existencia, nunca vigencia
```

---

## 🧭 Spec Kit: Desarrollo Guiado por Especificaciones

Este repositorio integra [Spec Kit](https://github.com/github/spec-kit) (GitHub), instalado como
skills de Claude Code en `.claude/skills/speckit-*`. Se usa para planear y construir cambios
medianos o grandes del ecosistema (nuevas fuentes, nuevos tipos de consulta, nuevos agentes) antes
de escribir código, en lugar de improvisar directamente sobre `agente-juridico-especializado.js`,
`lexa-super-router.js` o los transportes MCP.

### Principios del proyecto

Los principios rectores (sin alucinaciones, verificación multi-fuente, español jurídico por
defecto, trazabilidad, simplicidad) están en `.specify/memory/constitution.md`, derivados
directamente de las garantías de este documento. Actualízalos con:

```bash
/speckit-constitution
```

### Flujo recomendado para una funcionalidad nueva

```bash
/speckit-specify   "Descripción de la funcionalidad en términos de qué y por qué"
/speckit-clarify    # opcional: resolver ambigüedades antes de planear
/speckit-plan       "Stack y decisiones técnicas (Node.js, MCP, fuente X, etc.)"
/speckit-tasks
/speckit-analyze    # opcional pero recomendado si toca verificación de datos
/speckit-implement
```

Cada spec y plan se genera en español dentro de `specs/`, salvo identificadores técnicos, siguiendo
el principio III de la constitución.

---

## 📖 Ejemplos de Uso Práctico

### Caso 1: Consulta Rápida de Jurisprudencia

```bash
node agente-juridico-especializado.js consulta jurisprudencia \
  "abandono injustificado del trabajo consecuencias"
```

### Caso 2: Verificación Normativa

```bash
node agente-juridico-especializado.js consulta norma \
  "requisitos para terminar contrato por justa causa"
```

### Caso 3: Análisis de Situación Específica

```bash
node agente-juridico-especializado.js consulta analisis \
  "Cliente tiene conflicto de interés con su empleador. ¿Cómo procede?"
```

### Caso 4: Reporte Profesional

```bash
node agente-juridico-especializado.js consulta reporte \
  "Estado actual del derecho de huelga en Colombia"
```

---

## 🐛 Troubleshooting

**Error: "Agente no activado"**
- Ejecuta: `node agente-juridico-especializado.js activar`

**Error: "Fuente no disponible"**
- Verifica: `node agente-juridico-especializado.js fuentes`

**Resultado no verificado**
- El agente requiere múltiples fuentes - algunos temas pueden tener menos cobertura

---

## 📞 Soporte

**Rama:** `claude/colombia-legal-prospects-gask4u`  
**Sistema:** Agente Jurídico Especializado JAC (prototipo)  
**Versión:** 1.0  
**Última actualización:** 2026-12-17 (corrección de estado: fuentes con y sin conector)

---

**JAC - Abogados Asociados | Sistema de Investigación Jurídica Automatizada**


## JAC Elite v7.0: inteligencia jurídica y corporativa
En encargos materiales, aplicar también `skills/jac-elite-v7/SKILL.md` y los criterios `jac/datos/JAC-ELITE-V7-EVALUACIONES.md`. Complementan Gauntlet, no crean agentes paralelos ni amplían por sí solos conectores o capacidad de vigencia. El nivel avanzado es de diseño; verificar ejecución y limitaciones. No afirmar una aprobación profesional a partir de un PASS automático.


### Identidad institucional (vigente desde 2026-12-23)
Todo el ecosistema jurídico y corporativo propio de este repositorio, incluidos protocolos, skills, agentes, comandos y plugins, se adscribe a ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S. JAC y sus alias quedan como nomenclatura técnica subordinada. Preservar identidades de terceros, datos históricos, licencias e interfaces; no atribuir a ALIADO la propiedad de herramientas externas. Aplicar el control de identidad de `skills/jac-elite-v7/SKILL.md`.
