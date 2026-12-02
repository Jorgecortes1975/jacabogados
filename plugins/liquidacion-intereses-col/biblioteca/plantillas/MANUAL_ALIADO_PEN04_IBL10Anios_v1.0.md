# Manual de uso — ALIADO_PEN04_IBL10Anios (versión 1.0)

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.
Fecha de corte: 2 de diciembre de 2026. Estado: PENDIENTE_ACTUALIZACION.

## 1. Finalidad y alcance
Calcula el IBL promedio de los últimos 10 años para pensión de vejez, actualizado con IPC (Ley 100 de 1993, art. 21). Solo cubre la modalidad de 10 años; el modo de todo el tiempo no está en esta versión.

## 2. Requisitos previos
1. Historia laboral: IBC mensual por periodo de cotización.
2. IPC del DANE de los meses de inicio de cada periodo y del mes de corte. El libro trae la serie de 2003 a julio de 2026.

## 3. Pasos
1. En "2 DATOS DE ENTRADA", escriba el ID de expediente y la fecha de corte.
2. Ingrese los periodos en la tabla amarilla: inicio, fin e IBC mensual. Puede dejar filas vacías.
3. Revise "9 CONTROL DE CALIDAD": todas las filas deben decir OK.
4. Lea "6 RESULTADOS": días en ventana e IBL.

## 4. Metodología
Ventana = (fecha de corte − 10 años) + 1 día. Días en ventana = días entre el inicio efectivo y el fin efectivo, recortados a la ventana y a la fecha de corte. IBC actualizado = IBC × IPC del mes de corte / IPC del mes de inicio del periodo. IBL = suma de (IBC actualizado × días) / suma de días.

## 5. Interpretación
IBL: base para calcular la tasa de reemplazo (ver ALIADO_PEN09). Los días en ventana deben coincidir con lo que la historia laboral justifica.

## 6. Ejemplo con datos ficticios
Periodos: 01/07/2016 a 31/12/2016 con IBC 1.500.000 (184 días); 01/06/2016 a 31/07/2016 con IBC 1.000.000 (solo 31 días caen en la ventana); 2020 completo con IBC 2.000.000; 2024 completo con 3.000.000; 01/01/2026 a 30/09/2026 con 3.500.000 (181 días hasta el corte de 30/06/2026). Total 1.128 días; IBL = 3.158.995,97.

## 7. Actualización
Los valores del IPC se agregan en "4 BASE DE DATOS" con el mes como fecha (primer día del mes). Registre cada cambio en "10 HISTORIAL".

## 8. Compatibilidad
Microsoft Excel 2016 o superior, y LibreOffice. Sin macros.

## 9. Errores frecuentes
- "ERROR" en C1: falta el IPC del mes de corte en la base de datos.
- "ERROR" en C2: un periodo tiene fin anterior a inicio.
- Días en ventana mayores que la ventana: hay periodos solapados; revise la historia laboral.

## 10. Limitaciones y advertencias
1. PENDIENTE: convención de días por periodo y uso del IPC del mes de inicio, con providencia aplicable.
2. PENDIENTE: serie IPC anterior a 2003 (fuente DANE).
3. Herramienta de apoyo: no sustituye la verificación del abogado responsable.

## 11. Respaldo y recuperación
Guarde una copia con la fecha del cálculo. Para recuperar, use la copia de "07 RESPALDOS HISTORICOS" en Drive.
