# Registro de fuentes verificadas (actualizado el 2 de diciembre de 2026)

Regla de trabajo: un cambio en plantilla o código solo se hace con una referencia verificada en texto oficial o en la fuente indicada, y con prueba. Lo que no cumple esto figura como pendiente.

## Verificadas en texto
1. Código Sustantivo del Trabajo, art. 65 (leyes.co, vigente, actualizado 01/12/2026). Regla: un último salario diario por cada día de retardo, con límite de 24 meses para el caso del inciso 1 según el parágrafo 2; intereses a la tasa máxima de libre asignación desde el mes 25. PENDIENTE: el texto compilado mezcla dos redacciones; confirmar en el texto oficial de la Ley 789 de 2002, art. 29, y en la jurisprudencia (un comentario de febrero de 2026 indica inexequibilidad de una frase; no verificado).
2. CST, art. 186 (leyes.co, 01/12/2026): 15 días hábiles consecutivos de vacaciones por año de servicios. Confirma vacaciones = salario × 15/30 por año = salario/2 por año, usado en prestaciones().
3. CST, art. 249 (leyes.co, 17/11/2026): cesantía de un mes de salario por cada año, y proporcional por fracción. Confirma la base mensual. PENDIENTE: que el auxilio de transporte forme parte de la base de cesantías y prima (norma de la Ley 1 de 1963 a verificar).
4. CST, art. 306 (leyes.co, 01/12/2026): prima de 30 días de salario por año, pagada en dos cuotas (30 de junio y 20 de diciembre). Confirma prima = salario × 30/360 por año, usado en prestaciones().
5. CST, art. 168 (leyes.co, 01/12/2026): nocturno 35 %, extra diurno 25 %, extra nocturno 75 %, exclusivos entre sí. Usado en horas_extras().
6. Ley 2101 de 2021, arts. 2 y 3 (Función Pública, Gestor Normativo): jornada máxima de 42 horas semanales, con calendario de reducción 47 h, 46 h, 44 h y 42 h. Vigente desde el 15/07/2026. Usado en jornada_maxima_semanal().
7. Ley 2466 de 2025, art. 14, parágrafo transitorio (Función Pública): recargo dominical y festivo del 100 %, gradual a elección del empleador: 80 % desde 01/07/2025, 90 % desde 01/07/2026, 100 % desde 01/07/2027. Usado en recargo_dominical_festivo().
8. Histórico del Interés Bancario Corriente, Superfinanciera (página 10829; historial en idFile=1069305). Valores 2024-01 a 2026-12 usados en construir_i1_xlsx.py; tasas de usura 1,5 × IBC confirmadas en la página de la publicación 10116267.
9. IPC del DANE, serie de empalme 2003-2026 (archivo subido, actualizado 10/08/2026): usado en ipc_oficial.py. Incrementos de L5 validados (2021 a 2025).

## Pendientes de verificación en texto (no se cambian valores hasta confirmarlos)
1. Art. 65 CST: límite de 24 meses y alcance según salario (Ley 789/2002, art. 29; jurisprudencia).
2. Ley 52 de 1975 (intereses a cesantías 12 %): usado en prestaciones(); texto no leído.
3. Auxilio de transporte en base de cesantías y prima (Ley 1 de 1963, art. 7; jurisprudencia).
4. Acumulación del recargo dominical con la hora extra (jurisprudencia de la Sala Laboral de la Corte Suprema).
5. Convención de horas mensuales (42 × 30/7 = 180): es un cálculo de la plantilla, no una norma.
6. Prima de servicios del sector público (L8): factores y base según el decreto aplicable; no verificado.
7. Art. 64 CST (indemnización por despido) y art. 6 de la Ley 50 de 1990 (régimen anterior a 1993): usados en indemnizacion_despido(); texto no leído en esta sesión.
8. Art. 53 CST (suspensiones que afectan prima y vacaciones): mencionado en comentarios, no verificado.
9. Normas de intereses (arts. 1617 regla 3 C.C., 886 C.Co., 884 C.Co., 305 C.P., 2232 C.C., 1653 C.C.) y la regla de la DIAN (i4, i4A): texto no leído.
10. Plantillas pensionales (no recibidas) y plantillas i6, i8 (análisis preliminar).

## Verificadas en esta ronda (2 de diciembre de 2026): pensiones
10. Ley 100 de 1993, art. 14 (Gestor Normativo, Función Pública): reajuste anual por IPC; pensiones iguales al salario mínimo se reajustan con el mismo porcentaje del salario mínimo.
11. Ley 100 de 1993, art. 21 (Gestor Normativo): IBL de 10 años, o de toda la vida laboral si es más favorable con mínimo de 1.250 semanas; invalidez y sobrevivencia usan el tiempo inferior si es menor.
12. Ley 100 de 1993, art. 141 (Gestor Normativo): intereses de mora sobre mesadas a la tasa máxima vigente al momento del pago.
13. Ley 797 de 2003, art. 10 (Gestor Normativo y Senado): r = 65,50 − 0,50 s; 1,5 % por cada 50 semanas adicionales; tope de 80 % del IBL. Umbral de aplicación pendiente.
14. Corte Constitucional, C-083 de 2019 (relatoría oficial, extracto): confirma el aumento de 1,5 % por cada 50 semanas.
15. Decreto 0159 de 19 de febrero de 2026 (DAPRE): existencia y carácter transitorio. El valor de $1.750.905 es de fuente secundaria; pendiente de texto oficial.
16. SU-140 de 2019 (relatoría oficial, extracto): objeto de unificación sobre incrementos del 14 % y 7 %. Parte resolutiva pendiente.

## Pendientes de esta ronda
Véase casos/auditoria_plantillas_pensionales.md, sección 5 (12 pendientes), incluido el art. 37 Ley 100 (indemnización sustitutiva), que no llegó completo.

## Verificadas o confirmadas como existentes (2 de diciembre de 2026): bonos pensionales y reservas
17. Decreto 1748 de 1995 (Gestor Normativo, norma.php?i=1300): regula bonos tipo A del Decreto 1299 de 1994; el interés se liquida a la DTF pensional del art. 10 del Decreto 1299 de 1994. Verificado en extracto.
18. Decreto 1296 de 2022 (Gestor Normativo, norma.php?i=190486): existencia confirmada; contenido de comisión y factores pendiente de lectura.
19. Decreto 1833 de 2016 (Gestor Normativo, norma.php?i=85319): compilación del régimen pensional; existencia confirmada.
20. Decreto 1225 de 2024, art. 20: búsqueda sin resultados; no verificado.

## Verificadas en fuente oficial del Senado (consulta del 2 de diciembre de 2026)
21. Ley 100 de 1993, art. 37 (Indemnización sustitutiva de la pensión de vejez), secretariasenado.gov.co/senado/basedoc/ley_0100_1993.html. Texto: las personas que, habiendo cumplido la edad para la pensión de vejez, no hayan cotizado el mínimo de semanas y declaren su imposibilidad de continuar cotizando, tienen derecho a una indemnización equivalente a un salario base de liquidación promedio semanal multiplicado por el número de semanas cotizadas, al que se aplica el promedio ponderado de los porcentajes sobre los que cotizó el afiliado. PENDIENTE: vigencia expresa del artículo y su tratamiento jurisprudencial; el texto del extracto no trae notas de modificación.
22. Ley 797 de 2003, art. 9 (que modifica el art. 33 de la Ley 100), misma fuente. Edad: 62 hombres y 57 mujeres desde el 1 de enero de 2014. Semanas: 1.000 en cualquier tiempo, con incremento hasta 1.300 semanas en 2015. La fuente marca como INEXEQUIBLE, en relación con los efectos para las mujeres, el inciso del incremento de semanas (efectos diferidos). PENDIENTE: alcance del incremento de 1.300 semanas para mujeres, por la providencia de inexequibilidad.

## Verificadas en el Gestor Normativo de Función Pública (consulta del 11 de diciembre de 2026): plantilla PEN07
23. Ley 100 de 1993, art. 37 (norma.php?i=5248): texto consolidado coincide con el ítem 21; el Gestor no registra modificación del artículo en su texto.
24. Ley 797 de 2003, art. 9, parágrafo 2 (norma.php?i=7223): "se entiende por semana cotizada el periodo de siete (7) días calendario".
25. Ley 100 de 1993, art. 20, texto original (norma.php?i=5248): vejez 8 % en 1994, 9 % en 1995 y 10 % desde 1996, más 3,5 % para invalidez, sobrevivencia y administración. Art. 151: el Sistema General de Pensiones rige desde el 1 de abril de 1994 (servidores territoriales, a más tardar el 30 de junio de 1995).
26. Ley 797 de 2003, art. 7, que modifica el art. 20 de la Ley 100 (norma.php?i=7223): la tasa continúa en 13,5 %; +1 % desde el 1 de enero de 2004; +0,5 % desde 2005 y +0,5 % en 2006; facultad de +1 % desde 2008.
27. Decreto 4982 de 2007, art. 1 (norma.php?i=28144): tasa de 16 % desde el 1 de enero de 2008.
PENDIENTES: porcentajes del régimen del ISS de 1967 a marzo de 1994 (Decreto 3041 de 1966 y siguientes, no consultados).

## Releídas en el Gestor Normativo de Función Pública (consulta del 16 de diciembre de 2026): PEN07 v1.1

27. Ley 100 de 1993, art. 37 (norma.php?i=5248): texto literal transcrito en biblioteca/plantillas/MANUAL_ALIADO_PEN07_IndemnizacionSustitutiva_v1.1.md, sección 2. Coincide con los ítems 21 y 23; sin nota de modificación.
28. Ley 797 de 2003, art. 9 (norma.php?i=7223): numerales 1 (57 mujer y 62 hombre desde 2014) y 2 (1.000 semanas, hasta 1.300 en 2015) y parágrafo 2 (semana de 7 días). El Gestor registra la exequibilidad por la sentencia C-1037 de 2003 (parágrafo 3), la inexequibilidad parcial por la C-227 de 2004 y la exequibilidad condicionada por la C-989 de 2006 (parágrafo 4), y la exequibilidad por la C-228 de 2011. No anota inexequibilidad del incremento de semanas para mujeres. Discrepancia con el ítem 22 (Senado): PENDIENTE DE VERIFICACIÓN.
