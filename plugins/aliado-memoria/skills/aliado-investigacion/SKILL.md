---
name: aliado-investigacion
description: "Enruta la investigación de una cuestión a las skills de investigación y jurisprudencia del ecosistema y añade la matriz de fuentes con niveles A a D de ALIADO. Úsalo cuando el abogado pida la norma aplicable, la línea jurisprudencial de un punto o el estado de una cuestión. No usar cuando: la búsqueda se limite a una providencia o norma concreta (jurisprudencia-csj), se verifique una cita ya escrita (control-calidad-citas-col) o se analice el caso con fuentes ya reunidas (aliado-analisis)."
---

# Aliado Investigación

Versión 0.5. Estado de prueba: sin probar.

## Regla de integración

Buscar primero lo existente. Esta skill solo ordena el resultado.

1. Investigación general: investigacion-juridica-col.
2. Providencias: jurisprudencia-csj para la Corte Suprema, jurisprudencia-col para las demás cortes. Para una búsqueda multijurisdiccional, lexa-lab:lexa-router decide la fuente.
3. Capa ALIADO:
   a. Registrar cada fuente en la matriz con autoridad, número, fecha, vigencia verificada y fecha de consulta.
   b. Asignar nivel A a D según aliado-confianza. Sin fuente oficial no hay nivel A.
   c. Separar la ratio decidendi del obiter dictum.
   d. Buscar la posición contraria antes de cerrar.
4. Cierre: aliado-validacion.

## Reglas

1. Si la vigencia no se verificó, la fila dice "no verificada". No se presume vigente.
2. La ausencia de resultados no prueba que la regla no exista. Se dice expresamente.
3. Los datos de las partes de un caso no entran en la matriz de un tema general.
4. No atribuir a una corte una tesis que no se leyó en la providencia.

## Control de salida

1. Cada conclusión tiene fuente de nivel A o queda marcada.
2. Cada norma tiene fecha de consulta y vigencia verificada.
3. La línea jurisprudencial separa ratio y obiter.
4. Hay búsqueda de la posición contraria.
