# Validación de plantillas laborales L1 a L5 (2 de diciembre de 2026)

Revisión de las originales sin ejecutar macros. Cálculos de referencia en scripts/calculos_nomina.py con pruebas en tests/test_calculos_nomina.py (12 pruebas, todas en verde).

## L1. Comprobante de nómina
- Salud y pensión del trabajador al 4 % sobre el salario proporcional: correcto.
- Auxilio de transporte: se paga siempre; no se valida la condición de salario no superior a 2 SMMLV. Corregido en el módulo como pendiente.
- IBC mínimo (1 SMMLV) y máximo (25 SMMLV): no aplicados. Pendiente.
- Estado: fórmulas correctas en lo que cubre; faltan validaciones de IBC y de auxilio.

## L2. Liquidación de prestaciones
- Cesantías y prima sobre salario más auxilio, con 360 días: correcto.
- Intereses a cesantías del 12 % (Ley 52 de 1975): correcto según la plantilla; texto pendiente.
- Vacaciones sobre salario sin auxilio, días/720: correcto.
- DEFECTO REAL: los días se calculan como (año)*360 + (mes)*30 + (día final − día inicial + 1). Si el periodo termina el 31, la plantilla cuenta 31 días. Ejemplo: 1/01/2026 a 31/12/2026 da 361 días, no 360. Sobrepaga cesantías, intereses, prima y vacaciones en 1/360 cada una. Corregido en el módulo con la convención 30/360 (día 31 = 30).
- Inconsistencia menor: E21 usa ROUND y E22 no.

## L3. Horas extras y recargos
- Factores de la plantilla: extra diurna 1,25; extra nocturna 1,75; recargo nocturno 0,35; extra festiva diurna 2,0; extra festiva nocturna 2,5; recargo festivo diurno 0,75; recargo festivo nocturno 1,10. Coinciden con el artículo 168 del CST.
- Divisor de horas mensuales (F9) vacío: el usuario lo define sin orientación. Hay que indicar la jornada legal vigente y verificarla.
- Pendiente: si la Ley 2466 de 2025 modifica el recargo dominical o festivo para la fecha de liquidación.

## L4. Indemnización por despido y sanción moratoria
- Ley 789 de 2002: 30 días primer año, 20 días por año adicional con fracción proporcional: correcto.
- Régimen anterior a 1993 (45 y 15 días): coincide con la plantilla; texto pendiente.
- DEFECTO REAL: en la sección de contratos hasta un año, G12 = años − 1 puede ser negativo si el contrato dura menos de un año, y la indemnización adicional sale negativa. La sección de más de un año no tiene esa protección. El módulo rechaza periodos de menos de un año.
- La hoja tiene una parte de sanción moratoria que no se revisó en esta pasada. Pendiente.

## L5. Salarios y prestaciones dejados de percibir (incremento por inflación)
- Tabla de incrementos anuales: 2021 5,62 %; 2022 13,12 %; 2023 9,28 %; 2024 5,20 %; 2025 5,10 %. Validada contra la serie del DANE (diciembre a diciembre): coincide dentro de 0,004 puntos porcentuales.
- Intereses a cesantías: G × meses/100 equivale a 12 % de las cesantías de cada año: correcto.
- Vacaciones = prima/2 = salario anual/24: correcto.
- Pendiente: la plantilla aplica los incrementos por año completo; para fracciones de año, la regla de cálculo debe fijarse con la jurisprudencia aplicable.

## Resumen
- Dos defectos reales en las originales: conteo de días de 31 (L2) y años negativos (L4). Ambos corregidos en el módulo.
- Ninguna plantilla puede declararse válida sin confirmar: jornada legal (L3), recargos de la Ley 2466 de 2025 (L3), IBC y auxilio (L1), texto de las normas (todas).
- Integración: las funciones de nómina quedan en scripts/calculos_nomina.py para uso del ecosistema, con pruebas. Los libros .xlsx de L1 a L5 quedan para la siguiente tanda, después de decidir la jornada y el tratamiento de la Ley 2466.

## Actualización de L3 con texto oficial (2 de diciembre de 2026)
- Jornada máxima de 42 horas: Ley 2101 de 2021, arts. 2 y 3 (Gestor Normativo). Vigente desde el 15/07/2026. Calendario: 47 h (2023), 46 h (2024), 44 h (2025), 42 h (2026).
- Recargo dominical y festivo: Ley 2466 de 2025, art. 14, parágrafo transitorio. Valor general 100 %; gradual a elección del empleador: 80 % desde 1/07/2025, 90 % desde 1/07/2026, 100 % desde 1/07/2027. La plantilla original usa 75 %, que ya no corresponde a ninguna etapa vigente: DEFECTO CONFIRMADO. El módulo toma la fecha y acepta la elección del 100 %.
- Recargos de la hora: CST art. 168 (leyes.co, actualizado 01/12/2026): nocturno 35 %, extra diurno 25 %, extra nocturno 75 %. Coinciden con la plantilla.
- Pendiente de jurisprudencia: si el recargo dominical se acumula con la hora extra (la plantilla suma ambos). El art. 168 solo regula la exclusividad de sus propios recargos.
- Pendiente: convención de horas mensuales (42 × 30 / 7 = 180). No es un mandato legal.
- Pruebas: 49 en total, en verde.
