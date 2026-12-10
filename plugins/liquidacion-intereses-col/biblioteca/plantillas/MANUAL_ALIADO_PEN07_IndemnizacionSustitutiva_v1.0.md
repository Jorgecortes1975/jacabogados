# Manual ALIADO_PEN07_IndemnizacionSustitutiva v1.0

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.
Estado: PENDIENTE_VERIFICACION. Versión institucional de la plantilla P6 con los riesgos 1 a 3 de la auditoría corregidos (casos/auditoria_P6_indemnizacion_sustitutiva.md, sección 5).

## Fórmula

Decreto 1730 de 2001, art. 3: I = SBC × SC × PPC. Semana = 7 días calendario (Ley 797 de 2003, art. 9). SBC = Σ(semanas × salario indexado) / Σ semanas / 30 × 7. PPC = Σ(semanas × porcentaje) / Σ semanas.

## Uso

1. DATOS DE ENTRADA: expediente, fecha de reclamación y, por periodo, año, mes y día de inicio y de fin como números, y el salario mensual.
2. BASE DE DATOS: índice de actualización (IPC DANE 2003-2026 cargado) y porcentaje de cotización IVM por mes, certificado por la administradora.
3. Un periodo sin porcentaje (por ejemplo, anterior a 1967) bloquea el cálculo. Cargue el porcentaje con soporte o márquelo EXCLUIR = SI con motivo escrito.
4. Revise CONTROL DE CALIDAD. Con cualquier error, el resultado es BLOQUEADO.

## Pendientes

Mes de indexación (se usa el mes final del periodo, como en P6); regla del 45,45 % no automatizada; controles de edad y de declaración de imposibilidad (art. 4 del Decreto 1730 de 2001); serie de porcentajes sin verificar; referencias normativas de la hoja de notas de P6.

Regenerar: python3 scripts/construir_pen07_institucional.py. Ningún resultado queda aprobado sin la revisión del abogado responsable.
