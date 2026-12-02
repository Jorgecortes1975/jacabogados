# Manual de uso — ALIADO_PEN09_TasaReemplazoLey797 (versión 1.0)

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.
Fecha de corte: 2 de diciembre de 2026. Estado: PENDIENTE_ACTUALIZACION.

## 1. Finalidad y alcance
Calcula la tasa de reemplazo y la mesada inicial de una pensión de vejez con la fórmula de la Ley 797 de 2003, artículo 10: r = 65,5 − 0,5 s; incremento de 1,5 % por cada 50 semanas sobre el mínimo; tope de 80 %.

## 2. Requisitos previos
1. IBL en pesos, actualizado con IPC (Ley 100 de 1993, art. 21). Para actualizar, use ALIADO_PEN04_IBL10Anios.
2. Salario mínimo legal mensual del año de causación.
3. Semanas cotizadas.

## 3. Pasos
1. Abra el libro y diligencie las celdas amarillas de "2 DATOS DE ENTRADA": ID de expediente, ID de cliente, IBL, SMLMV, semanas y fecha de reconocimiento.
2. Revise "9 CONTROL DE CALIDAD": todas las filas deben decir OK.
3. Lea "6 RESULTADOS" y "7 INFORME".
4. Para otro asunto, copie el libro desde la biblioteca. No reutilice un libro con datos de otro expediente.

## 4. Metodología
s = IBL / SMLMV. Base = 65,5 − 0,5 s. Bloques = parte entera de (semanas − semanas mínimas) / 50. Tasa = mínimo entre 80 y máximo entre 0 y (Base + 1,5 × Bloques). Mesada = IBL × Tasa / 100; si es inferior al SMLMV, se toma el SMLMV.

## 5. Interpretación
Tasa de reemplazo: porcentaje del IBL que corresponde a la mesada inicial. "Se aplicó el mínimo = SI" significa que la fórmula daba una mesada inferior al salario mínimo. "Cumple semanas mínimas = NO" significa que la fórmula no debe aplicarse sin revisión.

## 6. Ejemplo con datos ficticios
IBL 3.000.000; SMLMV 1.300.000; 1.500 semanas; semanas mínimas 1.300.
s = 2,307692; Base = 64,346154; Bloques = 4; Incremento = 6; Tasa = 70,3462 %; Mesada = 2.110.384,62.

## 7. Actualización
Los parámetros de "3 PARÁMETROS NORMATIVOS" se cambian solo con fuente verificada. Registre cada cambio en "10 HISTORIAL". No modifique fórmulas: la hoja de cálculo está protegida sin contraseña en el motor.

## 8. Compatibilidad
Microsoft Excel 2016 o superior, y LibreOffice. Sin macros.

## 9. Errores frecuentes
- CONTROL "ERROR" en C1 o C2: revise que el IBL y el SMLMV sean mayores que cero.
- Mesada igual al SMLMV: se aplicó el mínimo; verifique el IBL.

## 10. Limitaciones y advertencias
1. PENDIENTE: umbral de aplicación de r = 65,5 − 0,5 s (texto completo del art. 10 Ley 797).
2. PENDIENTE: semanas mínimas de 1.300 (art. 9 Ley 797).
3. No aplica a regímenes de transición ni especiales sin revisión jurídica.
4. Herramienta de apoyo: no sustituye la verificación del abogado responsable.

## 11. Respaldo y recuperación
Guarde una copia del libro con la fecha del cálculo. Para recuperar, use la copia de la carpeta "07 RESPALDOS HISTORICOS" de Drive.
