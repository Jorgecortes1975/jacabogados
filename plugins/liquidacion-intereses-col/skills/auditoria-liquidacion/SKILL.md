---
name: auditoria-liquidacion
description: Control de calidad de una liquidación de intereses en Excel (fechas, tasas, cobertura de tramos, días, abonos, capitalización, errores de fórmula, tope legal, indexación) y protocolo de validación con pruebas de sensibilidad. Usar al revisar o antes de entregar un libro de liquidación.
---

# Auditoría de la liquidación

## Controles automáticos

La hoja AUDITORIA del libro ejecuta 24 controles con indicador verde, amarillo o rojo:

1. Fecha inicial de causación anterior o igual al corte.
2. Fechas de referencia no informadas.
3. Secuencia de fechas (origen antes de exigibilidad; sentencia antes de ejecutoria).
4. Periodos de tasa sin valor.
5. Tasas cargadas sin verificación completa.
6. Cobertura de tramos: días sin tasa o con tasas solapadas.
7. Días liquidados frente al periodo teórico (detecta días duplicados u omitidos).
8. Inicios de tramo no crecientes.
9. Errores de fórmula o de referencia.
10. Tasas superiores al tope legal de referencia (solo tipo moratorio).
11. Tasas equivalentes calculadas sin error.
12. Capitalización no autorizada.
13. Saldos negativos.
14. Abonos fuera de rango, sin fecha o sin valor.
15. Abonos del mismo día.
16. Abonos que exceden el saldo.
17. Diferencias entre subtotales y saldo consolidado.
18. Capacidad de tramos suficiente.
19. Periodo de suspensión coherente.
20. Duplicidad entre moratorios e indexación.
21. Indexación con IPC oficiales.
22. Liquidación anterior en firme informada.
23. Costas y agencias informadas.
24. Datos indispensables completos.

## Regla de estado

Cualquier control en rojo impide validar. Los amarillos exigen justificación escrita. Ningún resultado es verde en el estado final: la revisión y la firma del abogado son obligatorias.

## Protocolo de validación antes de entregar

1. Verificar la exactitud de las normas y tasas contra fuente oficial (ver `regimen-juridico-intereses`).
2. Revisar las fórmulas con dos o tres valores calculados a mano.
3. Modificar el capital y las fechas, y comprobar que los resultados cambian.
4. Verificar años bisiestos con el divisor de año calendario (2024 tiene 366 días).
5. Comprobar cambios de tasa entre periodos.
6. Simular pagos parciales y su imputación.
7. Verificar que no haya cobros duplicados entre intereses e indexación.
8. Confirmar que los consolidados coinciden con el detalle (control 17).
9. Recalcular el libro y comprobar cero errores de fórmula.
10. Restablecer los datos reales después de las pruebas, o entregar la plantilla vacía.
11. Registrar qué verificaciones se hicieron y cuáles quedaron pendientes.

## Pruebas automáticas del generador

Con `python3 scripts/construir_liquidacion.py <salida.xlsx> --prueba` se genera un libro con datos sintéticos. Sus resultados se comparan con un cálculo independiente en Python. Los datos sintéticos no corresponden a ningún proceso.

## Salida del control

Una tabla con control, resultado, indicador y acción requerida. Lo rojo se resuelve antes de entregar. Lo amarillo se justifica o se confirma.
