# Auditoría de plantillas P10-OM, P10B, P11, P12, P13, P14, P15 y P16

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

Fecha de corte: 2 de diciembre de 2026. Estado: revisión estática de fórmulas y celdas. No se ejecutaron macros. No se modificó ninguna plantilla de origen.

## 1. Nomenclatura y alcance

1. P10-MC: intereses de mora en cotizaciones. Corresponde a la P10 de la auditoría anterior (casos/auditoria_plantillas_pensionales.md).
2. P10-OM: cálculo actuarial de cotizaciones omisas (Decreto 1296 de 2022).
3. P10B: salario básico deflactado (art. 20 del Decreto 1225 de 2024). Tiene la misma estructura que la P4 y se consolida con ella (decisión confirmada).
4. P11: monto mensual de pensión en régimen de ahorro individual.
5. P12: bono pensional tipo A, modalidad 1 (ingreso después del 30 de junio de 1992).
6. P13: bono pensional tipo A, modalidad 2 (ingreso antes del 1 de julio de 1992).
7. P14: valor del bono con intereses a la fecha de pago (DTF pensional).
8. P15 y P16: IBL de las últimas 100 y 150 semanas.

## 2. Inventario

| Plantilla | Tipo | Hojas | Macros | Formato |
|---|---|---|---|---|
| P10-OM | Reserva actuarial, omisas | ReservaFC, DTF, IPC, TR, IPCDTF | 9 módulos | .xlsm |
| P10B | Salario deflactado | CALCULO-IPC, IPC, DATOS | 5 módulos | .xlsm |
| P11 | Pensión RAI | Calculos, IPC, TablasMortalidad | 4 módulos | .xlsm |
| P12 | Bono tipo A-1 | BC, DATOS, Hoja3 | 4 módulos | .xlsm |
| P13 | Bono tipo A-2 | ReservaFC, IPC | 7 módulos | .xlsm |
| P14 | Bono con intereses | DTF, IPC, TR, IPCDTF | 8 módulos | .xlsm |
| P15 | IBL 100 semanas | Hoja1 | Ninguna | .xlsx |
| P16 | IBL 150 semanas | Hoja1 | Ninguna | .xlsx |

## 3. Verificaciones de texto oficial realizadas en esta ronda

1. Decreto 1296 de 2022: existe en el Gestor Normativo (norma.php?i=190486). El texto de la comisión del 0,5 % y del factor de capital no se leyó. Pendiente.
2. Decreto 1748 de 1995 (Gestor Normativo, norma.php?i=1300): regula los bonos tipo A del Decreto 1299 de 1994 y señala que el interés se calcula a la tasa DTF pensional fijada por el artículo 10 del Decreto 1299 de 1994. Verificado en extracto.
3. Decreto 1833 de 2016 (compilación pensional, Gestor Normativo, norma.php?i=85319): existe. Compila el régimen pensional. Pendiente de lectura de los artículos citados por las plantillas.
4. Decreto 1225 de 2024, art. 20 (salario básico deflactado): la búsqueda no devolvió resultados. No verificado. Además, la P10-OM dice "Decreto 1225 del 2025" y la P10B dice "Decreto 1225 de 2024". La inconsistencia de año debe resolverse con el texto oficial.

## 4. Hallazgos por plantilla

### P10-OM. Cálculo actuarial de cotizaciones omisas

1. El factor F3 = [(1,03)^t − 1] / [(1,03)^(n+t) − 1] fija una tasa de 3 % en la fórmula. No se verificó que esa tasa sea la del Decreto 1296 de 2022. Pendiente.
2. La comisión por administración del 0,5 % (E29) se aplica después del valor de la reserva. Su base normativa no se verificó. Pendiente.
3. La celda I24 fija el factor del auxilio funerario en 5 salarios mínimos. La nota de E24 dice que se sobrescriba con 10 cuando el salario supere 5 salarios mínimos. Hay una instrucción contradictoria: la fórmula no cambia sola y la nota dice algo distinto de lo que hace la celda. Requiere una regla explícita y verificada.
4. La edad de referencia (57 mujeres, 62 hombres) está fijada en L12 y E14. La fuente es la Ley 797 de 2003, art. 9, que no se leyó en esta ronda. Pendiente.
5. La fórmula E11 aplica un redondeo por módulo (MOD) a la edad y la sube con ROUNDUP. Es una convención no documentada.
6. La reserva con intereses a la fecha de pago se calcula en la hoja DTF con la tasa DTF pensional. Esa tasa debe tener fuente verificada (art. 10 del Decreto 1299 de 1994, verificado en extracto; serie mensual, pendiente).

### P10B. Salario básico deflactado (art. 20, Decreto 1225 de 2024)

1. La hoja CALCULO-IPC, la hoja DATOS y las fórmulas M8 a M16 (M = J × H / H$502) son las mismas de la P4. Hay duplicidad. Decisión confirmada: consolidar la lógica con la P4 en una sola plantilla de IBL de toda la vida.
2. El Decreto 1225 de 2024, art. 20, no se verificó (sección 3, numeral 4). Hasta entonces la deflactación no puede usarse en una liquidación.
3. La columna C de DATOS (incrementos anuales desde 1950) no tiene fuente identificada. Igual que en la P4. Pendiente.
4. La celda M16 de la P10-OM remite a la P10B para el salario promedio. La remisión es correcta en intención, pero depende de que el art. 20 esté verificado.

### P11. Monto de pensión en régimen de ahorro individual

1. La fórmula anual E13 = VP × [i × (1+i)^n / ((1+i)^n − 1)] es la anualidad de capital recuperable. Es matemáticamente correcta para pagos vencidos en unidades de valor constante.
2. La nota N9 escribe mal la fórmula: el denominador aparece como (1+i)^n en lugar de (1+i)^n − 1. Corregir el texto de la nota antes de cualquier entrega.
3. El interés técnico J7 = 4 % está fijado en la celda. La nota N11 lo atribuye a la Resolución 0610 de 1994 de la Superfinanciera. No verificado. Pendiente.
4. Las tablas de mortalidad (TablasMortalidad) están fijadas en A5:B100 para el asegurado y en A5:B112 para el sobreviviente. Los rangos no coinciden, y la fuente (Resolución 1555 de 2010) no se verificó. Pendiente.
5. La edad se calcula con días sobre 30 y se divide entre 12. La convención se documenta en la celda K8, pero no hay validación del sexo: si I8 no es F ni M, la celda L8 queda vacía sin aviso.

### P12. Bono pensional tipo A, modalidad 1

1. La hoja DATOS calcula la tasa mensual de la RISS con la expresión ((C/100+1)^0,08333 − 1) × 12 × 100 / 12. El exponente 0,08333 es una aproximación de 1/12 que cambia el resultado. Corregir a 1/12 exacto antes de usar la tabla.
2. Las columnas de RISS (rendimiento de las reservas del ISS) no tienen fuente en la plantilla. Pendiente.
3. Las fórmulas de las columnas F a J están bien referenciadas a DATOS!A2:A820. Esto se verificó por lectura de fórmulas.
4. La hoja BC tiene 191 filas con fórmulas. El total y la fórmula final del bono no se leyeron en esta ronda. Pendiente de lectura completa.
5. Fundamento: Decreto 1299 de 1994 y Decreto 1748 de 1995 (existencia verificada; factores no leídos).

### P13. Bono pensional tipo A, modalidad 2

1. Los factores de selección F12, G12 y H12 (0,97; 0,90; 0,75) corresponden a la vinculación laboral con aporte en la fecha base. No se verificó su fuente. Pendiente.
2. La constante 1,03 de la fórmula F3 (E21) está fijada en la celda. Pendiente de verificación.
3. La constante 12,0419 en K10 no tiene explicación. Los meses por año son 12. Corregir o documentar.
4. La celda E18 (auxilio funerario de referencia) es MAX(E17, L19), es decir, el mayor entre la pensión de referencia y cinco salarios mínimos. El auxilio funerario no debería compararse con la pensión. Requiere revisión jurídica antes de usar.
5. Los rangos de búsqueda son inconsistentes: E14 usa ReservaFC!E67:E139 y L16 usa ReservaFC!E66:E138. Un desfase de una fila cambia el resultado. Unificar.
6. I11 toma el IPC de la columna F y K11 toma la columna D de la hoja IPC. Verificar que ambas columnas correspondan a la misma serie y tengan encabezado.
7. La celda L8 usa DATE(H5, I5, J5), donde H5, I5 y J5 se copian de la fecha de traslado. El rótulo de H8 dice "semanas cotizadas antes del traslado". Rótulo y fórmula no coinciden.

### P14. Valor del bono con intereses a la fecha de pago

1. La hoja DTF se usa para capitalizar con la DTF pensional. El texto del art. 10 del Decreto 1299 de 1994 se verificó en extracto. La cita del art. 7 del Decreto 1887 de 1994 en E19 no se verificó. Pendiente.
2. H13 = 2026 e I13 = "09" están fijados como fecha de liquidación. Son valores de ejemplo que pueden provocar un cálculo con fecha equivocada si no se cambian. Debe obligar a capturar la fecha.
3. La hoja IPCDTF y las 8 macros no se leyeron. Pendiente de lectura completa.

### P15. IBL de las últimas 100 semanas

1. Libro de fórmulas sin macros. El conteo de días usa 360 días por año y 30 por mes: H = (D−A)·360 + (E−B)·30 + (F−C) + 1.
2. El IBL se calcula como J = I / 30 × H, con I el IBC indexado. Es coherente con el conteo 30/360.
3. Base jurídica: el método de las últimas 100 semanas no es el de 10 años del art. 21 de la Ley 100. Es un criterio de la jurisprudencia de la Corte Suprema (Sala Laboral). No se verificó la providencia aplicable. Pendiente y de riesgo alto: no usar en un expediente sin la providencia.
4. El rótulo indica que el IBC puede indexarse con la tabla P3. La indexación debe documentarse por fórmula, no por instrucción.

### P16. IBL de las últimas 150 semanas

1. Misma estructura y misma observación jurídica que la P15. Pendiente la providencia que fije 150 semanas.
2. Consolidación propuesta con la P15: un solo libro con el número de semanas como parámetro. Pendiente de confirmación del usuario.

## 5. Decisiones registradas

1. Denominación: "ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S." en encabezados y casos. Confirmado.
2. Nomenclatura: P10 de mora pasa a P10-MC; P10-OM para omisas. Confirmado.
3. Consolidación: P10B con P4 en una sola plantilla de IBL de toda la vida. Confirmado. Ejecución pendiente, porque la P4 y la P10B son archivos de origen con aviso de titularidad y no se copian al repositorio.
4. Conteo de meses de mora: mes inicial incluido. Confirmado; aplica a P2, P5 y P7.

## 6. Riesgos

1. Alto: P15 y P16 usan un método jurisprudencial sin providencia verificada.
2. Alto: P13 compara el auxilio funerario con la pensión (E18).
3. Alto: P12 usa una aproximación de 1/12 en la tasa mensual de la RISS.
4. Medio: P10-OM y P13 tienen rangos de búsqueda desfasados.
5. Medio: P14 trae fecha de liquidación fijada en 2026-09.
6. Titularidad: las seis plantillas originales (P10-OM, P10B, P11, P12, P13, P14) y P15 y P16 llevan avisos de propiedad de terceros. Ninguna se copia al repositorio.

## 7. Pendientes de verificación

1. Texto del Decreto 1296 de 2022: comisión 0,5 % y factor de capital (P10-OM).
2. Art. 9 de la Ley 797 de 2003: edades de referencia (P10-OM y P13).
3. Texto del Decreto 1225 de 2024, art. 20, y resolución de año (P10B y P10-OM).
4. Resolución 0610 de 1994 y Resolución 1555 de 2010 (P11).
5. Fuente de las RISS del ISS (P12).
6. Providencia que fije el IBL de 100 y 150 semanas (P15 y P16).
7. Art. 7 del Decreto 1887 de 1994 y serie mensual DTF pensional (P14 y P10-OM).
8. Factores 0,97, 0,90 y 0,75 del bono tipo A (P13).
9. Lectura completa de la hoja BC de P12 y de las macros de P14.
