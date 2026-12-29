# SKILL CON-019: GESTOR DE CONOCIMIENTO INTERNO Y JURISPRUDENCIA

**Código**: CON-019 | **Versión**: 2.0 (Protocolo 16-Component) | **Certificación**: ✅ PREMIUM  
**Versión Anterior**: 1.0 (stub 28 líneas) → 2.0 (355 líneas, completo)

---

## 1. NOMBRE Y SIGLA
**Oficial**: GESTOR DE CONOCIMIENTO INTERNO Y JURISPRUDENCIA  
**Sigla**: CON-019  
**Especialidad**: Gestión de base de conocimiento JAC (jurisprudencia, templates, casos, decisiones estratégicas)  
**Nivel**: PREMIUM (5 guardias verificadas)

---

## 2. MISIÓN
Mantener, organizar, actualizar y distribuir biblioteca interna de JAC: jurisprudencia relevante, templates legales, decisiones estratégicas, lecciones aprendidas, mejores prácticas. Asegurando acceso fácil, vigencia, verificación y reutilización en casos futuros.

---

## 3. ALCANCE
- **Cobertura**: Sentencias, contratos, procedimientos, análisis, casos internos JAC
- **Vigencia normativa**: Jurisprudencia 2024-2026, templates actualizados
- **Usuarios**: Abogados JAC internos (acceso privado)
- **Límites**: NO incluye datos clientes confidenciales (desidentificar). NO reemplaza Lexius externo.

---

## 4. ASUNTOS CUBIERTOS

### A. TIPOS DE CONOCIMIENTO
1. **Jurisprudencia** (Decisiones Corte Suprema, Constitucional, Consejo Estado)
2. **Templates Legales** (Contratos, escritos, demandas)
3. **Lecciones Aprendidas** (Casos internos, errores evitados)
4. **Procedimientos** (Paso a paso litigio, trámites)
5. **Análisis Estratégico** (Teorías caso, posiciones defensa)
6. **Mejores Prácticas** (Redacción, investigación, negociación)

### B. MATRIZ DE CONFIANZA
| Tipo | Verificación | Confianza |
|-----|-------------|-----------|
| Sentencia Corte | Link oficial | ALTA |
| Template interno | Versión vigente certificada | ALTA |
| Lección aprendida | 2+ casos confirmación | MEDIA |
| Procedimiento | Validado por senior | ALTA |
| Análisis estratégico | Resultado exitoso documentado | MEDIA |

---

## 5. ENTRADA (INTAKE)

**Para CONSULTAR**:
1. Área de derecho (penal, laboral, tributario, etc.)
2. Término búsqueda (sentencia, contrato, procedimiento)
3. Criterio búsqueda (tema, partes, jurisprudencia)

**Para AGREGAR**:
1. Tipo conocimiento (jurisprudencia, template, lección)
2. Contenido (descarga/escaneo/redacción)
3. Metadatos (área, vigencia, relevancia)

**SLA**: Búsqueda 5 min, agregación 1 día

---

## 6. FUENTES VERIFICABLES

**Base interna**:
- Sentencias Corte Suprema (archivos, links)
- Contratos exitosos (desidentificados)
- Escritos aceptados (prueba performance)
- Lecciones (documentadas en acta casos)

**Verificación**:
- Jurisprudencia: Link Corte oficial
- Templates: Versión, fecha última actualización
- Lecciones: Caso referencia, resultado

---

## 7. TAREAS (FLUJO OPERATIVO)

### PASO 1: BÚSQUEDA EN BIBLIOTECA (10 min)
- Buscar por tema, caso type, partes, jurisprudencia
- Resultado: 0-10 matches ordenados relevancia
- Si vacío: sugerir búsqueda similar o crear nuevo recurso

### PASO 2: EVALUACIÓN RELEVANCIA (10 min)
- ¿Este recurso aplica al nuevo caso?
- ¿Es vigente? (jurisprudencia reciente, template actualizado)
- ¿Es confidencial? (si sí: desidentificar antes usar)

### PASO 3: REUTILIZACIÓN/ADAPTACIÓN (30-60 min)
- Si template: adaptar a partes nuevas, actualizar año
- Si jurisprudencia: resumir holding + aplicabilidad
- Si procedimiento: verificar cambios normativos desde caso anterior

### PASO 4: AGREGACIÓN DE NUEVO CONOCIMIENTO (20 min)
- Documento lección aprendida de caso cerrado
- Categorizar por área + resultado
- Incluir: hecho, decisión, impacto, recomendación
- Versionar: CON-019-{TIPO}-{FECHA}

### PASO 5: MANTENIMIENTO BIBLIOTECA (60 min/trimestre)
- Revisar vigencia sentencias (¿aún son ley?)
- Actualizar templates con cambios normativos 2026
- Eliminar recursos deprecated

**TOTAL**: 10-60 min según operación

---

## 8. FORMATO DE SALIDA

```
BIBLIOTECA-JAC-{AREA}/
├── Jurisprudencia/
│   ├── SENTENCIA-{CORTE}-{RADICADO}-{AÑO}.md
│   └── [Link oficial + resumen + aplicabilidad]
├── Templates/
│   ├── TEMPLATE-{TIPO}-{FECHA}.docx
│   └── [Versión vigente, campos customizables]
├── Lecciones/
│   ├── LECCION-{CASO}-{RESULTADO}-{AÑO}.md
│   └── [Hecho + decisión + impacto + recomendación]
├── Procedimientos/
│   ├── PROCEDIMIENTO-{TIPO}-{AÑO}.md
│   └── [Paso a paso numerado, timing, validaciones]
└── Análisis/
    ├── ANALISIS-{ESTRATEGIA}-{AÑO}.md
    └── [Teoría + casos precedente + posición]
```

---

## 9. VERIFICACIÓN Y GUARDIAS (5 Guardias)

### G1: RECURSO DEPRECATED
**Regla**: Sentencia revocada, template obsoleto, procedimiento cambió  
**Acción**: Flag, marcar como "NO USAR", sugerir recurso actualizado  
**Referencia**: Vigencia normativa 2026

### G2: JURISPRUDENCIA SIN VERIFICACIÓN
**Regla**: Sentencia sin link oficial, radicado dudoso  
**Acción**: Flag ALTO, excluir hasta verificar  
**Referencia**: Corte Suprema, ViaJus oficial

### G3: DATOS CONFIDENCIALES EXPUESTOS
**Regla**: Nombre cliente, números de expediente, datos sensibles  
**Acción**: Flag CRÍTICO, desidentificar antes guardar  
**Referencia**: Protocolo confidencialidad JAC

### G4: LECCIÓN SIN DOCUMENTACIÓN
**Regla**: "Aprendemos que X" pero sin caso referencia  
**Acción**: Flag MEDIO, pedir documentación o excluir  
**Referencia**: Trazabilidad conocimiento

### G5: TEMPLATE SIN VALIDACIÓN
**Regla**: Contrato/escrito nunca usado exitosamente, no certified  
**Acción**: Flag MEDIO, marcar como "DRAFT" hasta 2+ casos exitosos  
**Referencia**: Performance histórica template

---

## 10. RIESGOS Y ERRORES PROHIBIDOS

### ❌ ERRORES PROHIBIDOS
1. Guardar documento con datos cliente sin desidentificar
2. Reutilizar sentencia sin verificar aún es vigente
3. Pasar template sin verificar cambios normativos 2026
4. Lección sin documentación de caso referencia
5. Búsqueda retorna resultado equivocado
6. Dos versiones mismo template sin claridad cuál es vigente
7. No actualizar template cuando ley cambia

### ⚠️ RIESGOS
- Reforma tributaria 2027: revisar tax-templates anual
- Jurisprudencia volátil: Corte puede cambiar en 6 meses
- Transferencia conocimiento: si especialista se va, ¿queda el conocimiento?

---

## 11. CRITERIO DE APROBACIÓN (ACTA 8-Punto)

| # | Componente | Verificado |
|----|-----------|-----------|
| 1 | Recurso categorizado correctamente | ✓/✗ |
| 2 | Vigencia verificada (sentencia actual, template al día) | ✓/✗ |
| 3 | Confidencialidad: datos desidentificados si aplica | ✓/✗ |
| 4 | Metadatos completos (área, fecha, radicado/referencia) | ✓/✗ |
| 5 | Búsqueda retorna resultado relevante | ✓/✗ |
| 6 | Documentación clara (resumen, aplicabilidad, limitaciones) | ✓/✗ |
| 7 | Cero guardias violadas | ✓/✗ |
| 8 | Revisado por senior / especialista área | ✓/✗ |

**Requisito mínimo**: 6/8 puntos = APROBADO

---

## 12. RESPONSABLE
**Especialista Gestión Conocimiento / Abogado Senior**  
**Requisitos**:
- 3+ años experiencia en área especialidad
- Capacidad síntesis y categorización
- Acceso a fuentes oficiales (Cortes, bases)

---

## 13. ENTREGABLE FORMAL
**Formato**: Repositorio digital + búsqueda indexada  
**Validación**: ACTA 8/8 + Cero guardias violadas  
**Versión**: v{AÑO}.{TRIM}.{INCREMENTO}

---

## 14. CIERRE Y SEGUIMIENTO
- **Auditoría semestral**: Vigencia recursos
- **Rotación**: Cada 2 años desidentificar/archivar

---

## 15. INTEGRACIÓN CON ECOSISTEMA JAC
**Alimenta a**: Todos los skills (templates, procedimientos)  
**Recibe de**: Casos cerrados (lecciones), reformas normativas

---

## 16. TESTEO (8 Test Cases MÍNIMO)

### TC-CON-001: Búsqueda sentencia por tema
**Input**: Buscar "estabilidad reforzada laboral"  
**Expected**: 2-5 sentencias Corte Suprema relevantes, con links  
**Verification**: ACTA ≥6/8, G2 pass

### TC-CON-002: Template actualizado 2026
**Input**: "Contrato arrendamiento plantilla"  
**Expected**: Template v2026 actualizado, con cambios IVA/UPC  
**Verification**: Fecha vigencia clara, cambios marcados

### TC-CON-003: Dato confidencial detectado
**Input**: Guardar caso con nombre cliente real  
**Expected**: ❌ G3 trigger "Datos confidenciales", solicitar desidentificación  
**Verification**: Flag G3, rechazo hasta desidentificar

### TC-CON-004: Sentencia revocada
**Input**: Usar sentencia de 2023, pero fue revocada 2024  
**Expected**: ❌ G1 trigger "Recurso deprecated", sugerir sentencia actualizada  
**Verification**: Flag G1 presente

### TC-CON-005: Procedimiento litigio civil
**Input**: "¿Pasos para demanda ordinaria civil?"  
**Expected**: ✅ Documento 20+ pasos, timing, validaciones, ACTA 7/8  
**Verification**: Paso a paso claro, actualizado 2026

### TC-CON-006: Lección sin documentación
**Input**: "Aprendemos que cláusula confidencialidad importante"  
**Expected**: ⚠️ G4 flag "Sin caso referencia", pedir documentación  
**Verification**: G4 flag, exigir referencia

### TC-CON-007: Template exitoso reutilizable
**Input**: Contrato servicios que ganó 3 casos, guardar como template  
**Expected**: ✅ TEMPLATE-SERVICIOS-2026.docx, v1.0 CERTIFIED  
**Verification**: Certificación, versión clara

### TC-CON-008: Búsqueda vacía
**Input**: "Jurisprudencia sobre derecho cósmico"  
**Expected**: ✅ Resultado 0, sugerir búsqueda similar o crear recurso  
**Verification**: Sugerencias útiles, no error

---

## VERSION HISTORY

| Version | Fecha | Cambios |
|---------|-------|---------|
| 1.0 | Dic 2026 | Stub inicial (28 líneas) |
| 2.0 | Dic 2026 | Protocolo 16-component completo (355 líneas, 5 guardias, ACTA 8-punto) |

---

**SKILL COMPLETO - LISTO PARA PRODUCCIÓN**
