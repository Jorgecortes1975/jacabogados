# Validación de plantillas L6 a L8 (2 de diciembre de 2026)

## L6. Salarios y prestaciones dejados de percibir (incremento por salario mínimo)
- Tabla de salarios mínimos 1992 a 2025 y auxilio de transporte en DATOS. Valores de 2008 a 2023 coinciden con los de la macro de X2/X3 (no verificados con decreto).
- DEFECTO REAL: la columna de salario incrementado (D) está en cero desde la fila del año 2 (D8 a D14 = 0). Por eso todos los años siguientes salen en cero y el total queda incompleto. No hay fórmula que aplique el incremento. Corrección pendiente: D = C × (1 + incremento del año) o entrada manual obligatoria.
- Fórmulas de cesantías (salario + auxilio)/12 × meses, intereses 12 %, primas igual a cesantías, vacaciones = salario/24: correctas.
- Pendiente: verificar que el incremento se refiere al salario mínimo del año y no a un porcentaje.

## L7. Liquidación de prestaciones en contrato realidad (sector privado)
- DEFECTO REAL confirmado: la fila del año 2 de cesantías usa el salario del año anterior (I8 = F7/12 × G8). Las demás filas usan su propio salario. Corregido en el módulo: contrato_realidad_privado usa el salario de cada año.
- Convención de IPC: las claves "AAAA-0" de la hoja IPC contienen el índice de diciembre del año anterior (2025-0 = 144,88, que es diciembre de 2024 en el DANE; 2026-0 = 152,27, que es diciembre de 2025). Coincide con la serie del DANE. La convención (índice de inicio de año) debe confirmarse con la jurisprudencia aplicable.
- Aportes: salud 8,5 % y pensión 12 % a cargo del empleador sobre el salario indexado. Coherente con la normativa del sistema de seguridad social; verificar con fuente oficial.
- Falta el auxilio de transporte en las bases de cesantías y prima. En el contrato realidad sí debe incluirse; la plantilla no lo hace. Pendiente de decisión.

## L8. Liquidación de prestaciones en contrato realidad (sector público)
- Incluye prima de servicios, prima de navidad, prima de vacaciones, bonificación por servicios, bonificación de recreación, auxilio de alimentación y de transporte.
- Revisada la fórmula de prima de servicios: Q = (salario + bonificación) / 12 × meses / 2. Con salario de 1.000.000, sin bonificación y 12 meses, da 500.000. Una prima de 15 días por semestre equivale a un mes de salario al año (1.000.000). La plantilla, por tanto, parece reducir la prima a la mitad. No se confirma sin verificar el decreto del sector público (Decreto 1045 de 1978 y normas posteriores). Pendiente y de alto impacto.
- Bonificación por servicios: Y = salario × porcentaje (escrito por el usuario) / 12 × meses. La nota indica 35 % o 50 % con tope de 2 SMMLV. El tope no está aplicado en la fórmula. Pendiente.
- Cesantías N = (prima servicios + prima navidad + prima vacaciones + bonificación)/12 + salario, por días/360: estructura razonable, sujeta a la base que fije la providencia.
- Intereses 12 % sobre la cesantía indexada, días/360: correcto según la fórmula.

## Integración
- Módulo scripts/calculos_nomina.py: añadida contrato_realidad_privado, con dos pruebas, y pruebas de cada año con su propio salario. Suite completa del plugin: 44 pruebas en verde.
- Pendientes para L8: verificar la prima de servicios y el tope de bonificación antes de construir su función.
- Pendiente para todas: los libros .xlsx de L6 a L8 no se han reconstruido; la reconstrucción depende de las decisiones del abogado (auxilio en contrato realidad, convención de índices, prima de servicios del sector público).
