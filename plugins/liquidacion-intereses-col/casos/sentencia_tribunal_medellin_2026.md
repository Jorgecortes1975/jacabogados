# Caso de referencia: Sentencia de Segunda Instancia, Tribunal Superior de Medellín, Sala Séptima de Decisión Laboral

Proceso: ordinario laboral, radicado 050013105008202200355 01, acta 116.
Demandante: Diana Patricia Gutiérrez Cárdenas.
Demandadas condenadas: Asistencia y Logística Prehospitalaria de Antioquia S.A.S. (Alpha Ambulancias), principal, y Alianza Medellín Antioquia E.P.S. S.A.S. (Savia Salud E.P.S.), solidaria en 8,11 %.
Fecha de la sentencia: 30 de octubre de 2026. Corte solicitado para la liquidación: 30 de noviembre de 2026.
Fuente: documento aportado por el usuario (36 páginas). Verificado contra el texto de la providencia. No verificado contra la relatoría oficial.

## 1. Hechos que fijan el cálculo (verificados en la sentencia)

1. Periodo laborado: 25 de febrero de 2020 a 2 de julio de 2020. 128 días, sin contar el día inicial.
2. IBC mensuales de la tabla del numeral CUARTO: febrero 272.000 (6 días), marzo 877.803, abril 2.000.000, mayo 2.000.000, junio 1.841.600, julio 714.000 (2 días). Total: 7.705.403.
3. Salario de referencia del caso: 2.000.000 mensuales, según la demanda (la sentencia no lo adopta como base de la liquidación).

## 2. Reglas que el tribunal aplicó (deducidas de las cifras)

1. Salario diario = total devengado / días laborados = 7.705.403 / 128 = 60.198,46.
2. Cesantías y prima = salario mensual (diario × 30) × 128 / 360.
3. Vacaciones = salario mensual × 128 / 720.
4. Intereses a cesantías = cesantías × 128 × 12 % / 360.
5. Moratoria del artículo 65 CST = salario diario × 720 días (24 meses de 30 días), periodo del 2 de julio de 2020 al 2 de julio de 2022.
6. Redondeo: al peso más cercano; los intereses a cesantías se truncan.

Nota de método: estas reglas son las que reproducen las cifras de la sentencia. No son reglas generales verificadas en fuente oficial. La tasa de 12 % para intereses a cesantías y el tope de 24 meses no se verificaron en el texto oficial de la ley.

## 3. Resultado: reproducción de las cifras de la sentencia

| Concepto | Calculado | Sentencia | Diferencia |
|---|---|---|---|
| Cesantías | 642.117 | 642.117 | 0 |
| Intereses a cesantías | 27.396 | 27.396 | 0 |
| Sanción por no pagar intereses a cesantías | 27.396 | 27.396 | 0 |
| Prima | 642.117 | 642.117 | 0 |
| Vacaciones | 321.058 | 321.058 | 0 |
| Moratoria art. 65 CST | 43.342.892 | 43.342.892 | 0 |

Principal condenado (sin intereses posteriores a 2022): 45.002.976.

## 4. Lo que queda abierto al 30 de noviembre de 2026

1. Intereses moratorios sobre cesantías y prima desde el 3 de julio de 2022 hasta el pago. Base: 1.284.234. Días desde el 3/07/2022 hasta el 30/11/2026: 1.612. Tasa: la máxima de créditos de libre asignación que certifica la Superfinanciera, mes a mes. Sin tasa verificada, el resultado es PENDIENTE. Sensibilidad (intereses simples, base × tasa × días / 360):

| Tasa anual | Intereses |
|---|---|
| 4 % | 230.021 |
| 6 % | 345.031 |
| 8 % | 460.041 |
| 10 % | 575.051 |
| 12 % | 690.062 |

Cada punto porcentual anual equivale a 115.005 pesos aproximadamente. La cifra real depende de la tasa de cada mes, que no se ha cargado.

2. Indexación de intereses a cesantías y de vacaciones, según la fórmula de la sentencia (IPC final / IPC inicial). Requiere los índices del DANE de la fecha en que debió pagarse y de la fecha de pago. PENDIENTE.
3. Costas en segunda instancia: 1 SMLMV por cada demandada. PENDIENTE del SMLMV 2026.
4. Cálculo actuarial de la pensión (Decreto 1887 de 1994) a favor de Porvenir S.A. No calculado: requiere el método del decreto y los parámetros de la administradora.
5. Condena solidaria de Savia Salud E.P.S. por 8,11 % de las condenas. Sobre el principal de 45.002.976 sería 3.649.741 aproximadamente. La base exacta (si incluye o no la moratoria) debe confirmarse en la sentencia; no se resuelve aquí.

## 5. Cuatro observaciones sobre el módulo y las skills

1. La regla por defecto del módulo (último salario / 30) no reproduce esta sentencia. Para este caso se usa el método deducido, documentado en el script del caso.
2. El tope de 24 meses que aplica esta sentencia coincide con el límite que mencionaban las fuentes secundarias para el artículo 65. Eso no prueba el texto vigente: la sentencia es una aplicación judicial y no la norma.
3. La liquidación de intereses post 2022 necesita la tabla de tasas de libre asignación de la Superfinanciera, que no está cargada en el libro. La hoja TASAS del libro puede recibirla, pero sin valores verificados el resultado no es definitivo.
4. Las cifras de la sentencia coinciden con el método; esto prueba la consistencia interna del cálculo, no que el tribunal haya aplicado la ley correctamente.

## 6. Pruebas

Archivo `tests/test_caso_sentencia_medellin.py`: verifica las seis cifras de la tabla del numeral 3, la base y los días posteriores a 2022, el principal condenado y la linealidad de la sensibilidad. Resultado al 2026-12-02: 17 pruebas en el conjunto del plugin, todas en verde.
