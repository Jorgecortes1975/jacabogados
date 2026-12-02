# Manual de uso — ALIADO_LAB04_IndemnizacionDespido (versión 1.0)

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S. Fecha de corte: 2 de diciembre de 2026. Estado: PENDIENTE_VERIFICACION.

## Finalidad
Calcula la indemnización por terminación unilateral sin justa causa de un contrato a término indefinido (CST art. 64, Ley 789 de 2002).

## Fundamento verificado en texto
CST art. 64 (leyes.co, actualizado el 1 de diciembre de 2026):
- Salario inferior a 10 SMMLV: 30 días si el servicio no supera un año; después, 20 días por cada año adicional, proporcionalmente por fracción.
- Salario igual o superior a 10 SMMLV: 20 días si el servicio no supera un año; después, 15 días por cada año adicional.

## Pasos
1. En "2 DATOS DE ENTRADA" escriba expediente, cliente, salario mensual, SMMLV del año de terminación, fecha de inicio, fecha de terminación y tipo de contrato.
2. Revise "9 CONTROL DE CALIDAD": todas las filas deben decir OK. El control C3 solo acepta contrato indefinido.
3. Lea "6 RESULTADOS" y "7 INFORME".

## Metodología
Años = días 30/360 / 360. Régimen: MENOR si salario < 10 × SMMLV; MAYOR si no. Días del primer año = 30 (MENOR) o 20 (MAYOR). Días adicionales = 20 (MENOR) o 15 (MAYOR) por cada año después del primero, y 0 si el servicio es de un año o menos. Indemnización = salario / 30 × días totales.

## Ejemplos ficticios (verificados en el libro)
- Salario 2.000.000, SMMLV 877.803, 01/01/2020 a 31/12/2022: MENOR; 70 días; indemnización 4.666.666,67.
- Salario 2.000.000, mismo SMMLV, 01/01/2020 a 30/06/2020: 30 días; indemnización 2.000.000.
- Salario 20.000.000, SMMLV 1.300.000, 01/01/2020 a 31/12/2022: MAYOR; 50 días; indemnización 33.333.333,33.

## Advertencias y pendientes
1. FUERA DE ALCANCE: contrato a término fijo, obra o labor; régimen anterior a 1993 (art. 6 Ley 50 de 1990); sanción moratoria del art. 65 CST.
2. PENDIENTE: convención de salario diario (salario / 30) y de año (360 días) según jurisprudencia.
3. No sustituye la verificación del abogado responsable.

## Respaldo
Guarde una copia con la fecha del cálculo. Recuperación desde "07 RESPALDOS HISTORICOS" en Drive.
