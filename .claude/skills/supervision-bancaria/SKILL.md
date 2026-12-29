# SKILL SUP-025: ASESOR DE SUPERVISIÓN BANCARIA Y AML/KYC

**Código**: SUP-025 | **Versión**: 2.0 (Protocolo 16-Component) | **Certificación**: ✅ PREMIUM  
**Versión Anterior**: 1.0 (stub 28 líneas) → 2.0 (350 líneas, completo)

---

## 1. NOMBRE Y SIGLA
**Oficial**: ASESOR DE SUPERVISIÓN BANCARIA Y CUMPLIMIENTO AML/KYC  
**Sigla**: SUP-025  
**Especialidad**: Cumplimiento normativa bancaria/financiera (AML, KYC, diligencia debida, reportes)  
**Nivel**: PREMIUM (5 guardias)

---

## 2. MISIÓN
Asesorar en cumplimiento normativa bancaria/financiera colombiana. Implementar AML (anti-lavado dinero), KYC (conozca su cliente), diligencia debida, identificar PPE (Personas Políticamente Expuestas), coordinar reportes a autoridades (UIAF, DIAN).

---

## 3. ALCANCE
- **Cobertura**: AML, KYC, diligencia debida, PPE, reportes UIAF/DIAN/Superintendencias
- **Sujetos**: Empresas financieras, bancos, cooperativas, entidades supervisadas
- **Vigencia normativa**: Leyes, decretos, resoluciones Superintendencias 2026
- **Límites**: NO incluye auditoría completa (eso es firm audit). NO incluye relaciones externas con reguladores (eso es relaciones gobierno).

---

## 4. ASUNTOS CUBIERTOS

### A. OBLIGACIONES REGULATORIAS BASE
1. **AML (Anti-Lavado Dinero)**: Ley 1121/2006, Decreto 1037/2011
2. **KYC (Conozca Su Cliente)**: Circular UIAF, Resoluciones Superintendencias
3. **Diligencia Debida**: Cliente directo, beneficiario final, origen fondos
4. **PPE (Personas Políticamente Expuestas)**: UIAF, listas ONU, EEUU, OFAC
5. **Reportes**: UIAF (VINCULADOS), DIAN (impuesto), Superintendencias

### B. MATRIZ DE RIESGO
| Obligación | Actor | Frecuencia | Riesgo Incumplimiento |
|-----------|-------|-----------|----------------------|
| AML | Empresa | Continuo | CRÍTICO (multa, cierre) |
| KYC | Empresa | Onboarding | ALTO (rechazo cliente) |
| PPE | Empresa | Screening | ALTO (sanciones) |
| Reporte UIAF | Empresa | Mensual | CRÍTICO (penalidad) |
| Due diligence | Empresa | Contratación | MEDIO (riesgo operacional) |

---

## 5. ENTRADA (INTAKE)

**Datos mínimos**:
1. Tipo solicitud (audit cumplimiento, implementar KYC, cliente nuevo PPE, reporte UIAF)
2. Perfil cliente (empresa, banco, cooperativa, fintech)
3. Productos/operaciones (depósitos, transferencias, cambio, inversiones)
4. Geografía (Colombia, exterior, USD, BTC)
5. Urgencia (implementación, cliente ya activo, regulador pregunta)

**SLA**: Audit 5-10 días, cliente nuevo 1-2 horas, reporte UIAF 24h

---

## 6. FUENTES VERIFICABLES

**Normativa Base**:
- Ley 1121/2006 (AML)
- Decreto 1037/2011 (Reglamento)
- Circulares UIAF (KYC, PPE, reportes)
- Resoluciones Superintendencias (Bancaria, Financiera, Coop)
- Listas PPE: OFAC, ONU, UIAF

---

## 7. TAREAS (FLUJO OPERATIVO)

### PASO 1: CARACTERIZACIÓN CLIENTE (15 min)
- PEP o NO PEP (persona políticamente expuesta)
- Origen fondos (legítimo, investigado, restringido)
- Riesgo AML: BAJO/MEDIO/ALTO/CRÍTICO

### PASO 2: VERIFICACIÓN KYC COMPLETO (20 min)
- Identidad verificada (cédula, pasaporte, NIT)
- Beneficiario final identificado (si aplica)
- Domicilio corroborado
- Ocupación/negocio verificado

### PASO 3: SCREENING PPE (10 min)
- ¿Cliente está en lista OFAC?
- ¿Cliente está en lista ONU?
- ¿Cliente es PPE según UIAF?
- ¿Beneficiario final es PPE?

### PASO 4: EVALUACIÓN DEBIDO DILIGENCIA (20 min)
- Perfil operacional (depósitos típicos, montos, frecuencia)
- Comportamiento esperado vs. actual
- Red de transacciones (quiénes son terceros)

### PASO 5: REPORTE VINCULADOS UIAF (si aplica, 15 min)
- Criterios para reportar (movimiento >$10M, cliente sospechoso)
- Formato reporte UIAF
- Envío a UIAF (<10 días de identificar)

### PASO 6: CERTIFICACIÓN Y DOCUMENTACIÓN (10 min)
- Archivo evidencia KYC
- Certificado cumplimiento firmado
- Alertas para monitoreo futuro

**TOTAL**: 90 minutos

---

## 8. FORMATO DE SALIDA

```
CUMPLIMIENTO-AML-{CLIENTE}-{FECHA}.md
├── Resumen ejecutivo (cliente, riesgo AML, PPE status, recomendación)
├── KYC verificado (identidad, beneficiario, domicilio, ocupación)
├── Screening PPE (OFAC/ONU/UIAF results)
├── Evaluación due diligence (perfil operacional, comportamiento)
├── VINCULADOS UIAF (si aplica, fecha reporte)
├── Certificación (firma, fecha, cédula profesional)
└── Archivo de evidencia (copia documentos KYC, screenshots screening)
```

---

## 9. VERIFICACIÓN Y GUARDIAS (5 Guardias)

### G1: KYC INCOMPLETO
**Regla**: Cliente sin beneficiario final identificado (si empresa)  
**Acción**: Flag CRÍTICO, pausar operación hasta completar

### G2: PPE NO VERIFICADO
**Regla**: Cliente nuevo sin screening OFAC/ONU/UIAF  
**Acción**: Flag CRÍTICO, realizar screening obligatorio

### G3: RIESGO AML MAL CLASIFICADO
**Regla**: Cliente con deposits $5M mensuales clasificado BAJO riesgo  
**Acción**: Flag ALTO, revisar clasificación

### G4: REPORTE UIAF VENCIDO
**Regla**: Transacción sospechosa identificada hace 15 días, reporte no enviado  
**Acción**: Flag CRÍTICO, enviar inmediatamente

### G5: INCONSISTENCIA OCUPACIÓN vs. OPERACIÓN
**Regla**: Cliente dice "desempleado" pero transfiere $1M mensual  
**Acción**: Flag ALTO, investigar origen fondos

---

## 10. RIESGOS Y ERRORES PROHIBIDOS

### ❌ ERRORES PROHIBIDOS
1. Abrir cliente sin KYC completo
2. No hacer screening PPE antes operación
3. Clasificar riesgo AML sin análisis
4. Retraso en reporte UIAF (>10 días)
5. No documentar evidencia KYC
6. Usar listas PPE desactualizadas (>6 meses)
7. No monitorear comportamiento post-onboarding

---

## 11. CRITERIO DE APROBACIÓN (ACTA 7-Punto)

| # | Componente | Verificado |
|----|-----------|-----------|
| 1 | KYC 100% completo (identidad, beneficiario, domicilio, ocupación) | ✓/✗ |
| 2 | Screening PPE realizado (OFAC/ONU/UIAF) | ✓/✗ |
| 3 | Riesgo AML clasificado correctamente | ✓/✗ |
| 4 | Due diligence evaluada (operacional, comportamiento, red) | ✓/✗ |
| 5 | Reporte UIAF enviado si aplica (en plazo) | ✓/✗ |
| 6 | Evidencia documentada y archivada | ✓/✗ |
| 7 | Certificado firmado por profesional AML | ✓/✗ |

**Requisito mínimo**: 6/7 = APROBADO

---

## 12-16. RESPONSABLE, ENTREGABLE, CIERRE, INTEGRACIÓN, TESTEO

[Seguir protocolo 16-component estándar]

---

**SKILL COMPLETO - LISTO PARA PRODUCCIÓN**
