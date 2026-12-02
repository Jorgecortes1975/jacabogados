# Manual de uso — ALIADO_LAB05_PrestacionesIPC (versión 1.0)

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S. Fecha de corte: 2 de diciembre de 2026. Estado: PENDIENTE_VERIFICACION.

## Finalidad
Indexa un salario con el IPC de diciembre a diciembre (DANE) y calcula cesantías, intereses, prima y vacaciones de cada año completo posterior al año base.

## Pasos
1. En "2 DATOS DE ENTRADA" escriba expediente, cliente, año base (2020 a 2024), salario de ese año y año final (2021 a 2025).
2. Revise "9 CONTROL DE CALIDAD": todas las filas deben decir OK.
3. Lea "6 RESULTADOS" y "7 INFORME".

## Metodología
Incremento del año t = IPC diciembre t / IPC diciembre t−1 − 1. Salario del año t = salario base × producto de (1 + incremento) desde el año siguiente al base hasta t. Cesantías = salario / 12 por año. Intereses = 12 % de cesantías. Prima = cesantías. Vacaciones = prima / 2. Redondeo a peso por año.

## Ejemplo ficticio
Salario base 1.000.000 en 2020; año final 2025. Salario 2025: 1.443.591. Total cesantías 531.151; intereses 63.737; prima 531.151; vacaciones 265.577 (diferencias de 1 a 2 pesos frente a cálculo sin redondeo por año).

## Advertencias y pendientes
1. PENDIENTE: el 12 % de intereses sobre cesantías (Ley 52 de 1975; texto no leído).
2. PENDIENTE: regla para fracciones de año (la jurisprudencia aplicable no está verificada).
3. PENDIENTE: vacaciones = prima / 2; criterio de la plantilla L5, no verificado en texto del CST art. 186 para este cálculo.
4. Herramienta de apoyo: no sustituye la verificación del abogado responsable.

## Respaldo
Guarde una copia con la fecha del cálculo. Recuperación desde "07 RESPALDOS HISTORICOS" en Drive.
