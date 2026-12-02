# Manual de uso — ALIADO_LAB01_ComprobanteNomina (versión 1.0)

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S. Fecha de corte: 2 de diciembre de 2026. Estado: PENDIENTE_VERIFICACION.

## Finalidad
Calcula devengados, deducciones del trabajador (salud y pensión) y neto a pagar de un periodo de nómina.

## Pasos
1. En "2 DATOS DE ENTRADA" escriba expediente, cliente, salario mensual, días pagados (0 a 30) y auxilio de transporte mensual (0 si no aplica).
2. Revise "9 CONTROL DE CALIDAD": todas las filas deben decir OK.
3. Lea "6 RESULTADOS" y "7 INFORME".

## Metodología
Salario del periodo = salario / 30 × días. Auxilio del periodo = auxilio / 30 × días. Devengado = salario + auxilio del periodo. Salud = pensión = salario del periodo × porcentaje (4 % en la plantilla original). Neto = devengado − salud − pensión.

## Ejemplo ficticio (verificado en el libro)
Salario 2.000.000, 30 días, auxilio 200.000: devengado 2.200.000; salud 80.000; pensión 80.000; neto 2.040.000.

## Advertencias y pendientes
1. PENDIENTE: porcentajes de salud y pensión del trabajador (el 4 % viene de la plantilla original, sin texto oficial leído).
2. PENDIENTE: IBC mínimo (1 SMMLV) y máximo (25 SMMLV), que la plantilla no aplica.
3. PENDIENTE: condición del auxilio de transporte (salario no superior a 2 SMMLV) y su valor del año. El libro no aplica esa condición: usted escribe el auxilio que corresponda.
4. No sustituye la verificación del abogado responsable.

## Respaldo
Guarde una copia con la fecha del cálculo. Recuperación desde "07 RESPALDOS HISTORICOS" en Drive.
