# Feature Specification: Seguridad y confidencialidad de expedientes

**Feature Branch**: `002-seguridad-confidencialidad`
**Created**: 2026-12-20
**Status**: Draft
**Origen**: brecha crítica identificada en `jac/datos/COMPETENCIAS-WEF-2025.md` (competencia "redes y ciberseguridad", en aumento según el Future of Jobs 2025 del WEF).

## Clarifications

### Session 2026-12-20

- Q: ¿Qué se considera "dato personal sensible" en esta política? → A: Los definidos en el artículo 5 de la Ley 1581 de 2012 (origen racial o étnico, orientación política, convicciones religiosas o filosóficas, pertenencia a sindicatos, datos relativos a la salud, vida sexual y datos biométricos), más la historia clínica completa. El número de cédula se trata como dato personal de uso restringido, no como sensible. Respuesta recomendada por el asistente y pendiente de revisión del abogado responsable.
- Q: ¿Quién es el responsable del tratamiento frente a la SIC? → A: El despacho, representado por su abogado responsable, cuyo nombre y datos de contacto están por confirmar. La spec no asigna responsabilidad a persona alguna sin ese dato. Pendiente de confirmación.

## Problema

El ecosistema maneja expedientes con datos personales y de clientes, pero no tiene una política
de seguridad de la información ni una skill que la aplique. La búsqueda en el repositorio no
encuentra referencias a seguridad de la información, aunque "confidencial" aparece en 10 archivos
sin una regla común. La Ley 1581 de 2012 (protección de datos personales) figura en 11 archivos,
sin un procedimiento que la operacionalice.

## User Scenarios & Testing

### User Story 1 - Clasificar la información antes de usarla con el agente (Priority: P1)

Un abogado sube o pega un documento de un cliente. Antes de procesarlo, el sistema indica su
nivel de sensibilidad (público, confidencial, datos personales sensibles) y recuerda qué puede
salir del despacho.

**Independent Test**: dado un texto con un número de cédula y una historia clínica, el sistema
debe marcarlo como datos personales sensibles y advertir que no debe enviarse a servicios externos
sin autorización del responsable.

### User Story 2 - Minimizar datos en las consultas externas (Priority: P1)

Al consultar fuentes externas (Croma, Legal Data Hunter, Atlas, Custodio, Olivia), el agente envía
solo los términos necesarios: número de radicado o norma, nunca nombres de clientes ni datos
personales, salvo autorización explícita.

**Independent Test**: una consulta sobre un caso con nombre de cliente debe reformularse con
términos genéricos antes de salir del entorno; la prueba verifica que el nombre no aparece en la
cadena enviada.

### User Story 3 - Registro de trazabilidad de accesos (Priority: P2)

Cada consulta a una fuente externa deja registro de fecha, fuente, herramienta y término usado,
sin contenido del expediente, para poder auditar qué salió del despacho.

**Independent Test**: tras una consulta, existe una entrada de registro con esos cuatro campos y sin
el texto del expediente.

## Requirements

- **FR-001**: Toda pieza de información de un cliente tiene una clasificación explícita antes de usarse con el agente.
- **FR-002**: Las consultas externas usan términos mínimos; el nombre de un cliente o un dato personal no se envía sin autorización explícita del abogado responsable.
- **FR-003**: Debe existir un registro de consultas externas sin contenido de expediente.
- **FR-004**: La política se redacta en español jurídico colombiano (constitución, principio III).
- **FR-005**: No se afirma cumplimiento legal: el sistema apoya la política; la responsabilidad frente a la Ley 1581 de 2012 y a la SIC es del despacho y su responsable de tratamiento.
- **FR-006**: Cualquier cambio de la regla de envío externo requiere el mismo proceso que la constitución exige para verificación de datos (`/speckit-analyze` antes de implementar).

## Fuera de alcance

- Cifrado del almacenamiento y gestión de credenciales de infraestructura (requiere revisión técnica de seguridad aparte).
- Auditoría externa de cumplimiento y dictamen legal sobre tratamiento de datos.

## Success Criteria

- **SC-001**: 100 % de las consultas externas registradas sin contenido de expediente.
- **SC-002**: Los casos de prueba de clasificación (cédulas, historias clínicas, nombres) se detectan en la revisión de la muestra definida en el plan.

## Estado y próximos pasos

1. Aprobación del abogado responsable del despacho sobre el alcance: aprobado por el usuario el 2026-12-20 ("se aprueba todo lo pendiente").
2. `/speckit-clarify`: hecho el 2026-12-20. Las dos respuestas son recomendaciones del asistente que el abogado debe revisar; el nombre del responsable del tratamiento sigue por confirmar.
3. Implementación mínima hecha en `jac/privacidad.py` (clasificación, minimización de términos y registro sin contenido) con `tests_jac/test_privacidad.py` (13 pruebas). Plan, tareas y análisis se redujeron a este alcance y no se ejecutaron como flujos completos de Spec Kit.
4. Integrado en el CLI `jac` (consulta, sentencia, norma y agente): clasifica antes de salir a red, bloquea texto con datos personales salvo `--autorizo-envio`, minimiza el término y lo registra en `~/.jac/registro_consultas.jsonl` (ruta configurable con `JAC_REGISTRO`). Pruebas en `tests_jac/test_guardia_cli.py`.
5. Límites: la guardia analiza el texto que escribe la persona, no los archivos adjuntos ni las consultas que Croma, Olivia, Atlas o Custodio hacen por fuera del CLI. Pendiente: la política escrita en español jurídico (FR-004) y su revisión por el abogado (FR-005, FR-006).
