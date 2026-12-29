---
name: aliado-prompts
description: "Entrega prompts listos para copiar para pensar, decidir, planear, aprender y analizar documentos. Úsalo cuando el abogado pida un prompt para criticar una idea, decidir entre opciones, lograr una meta, aprender una habilidad, buscar oportunidades, exprimir un documento o recibir asesoría estratégica. No usar cuando: se pida un prompt para un escrito o actuación jurídica (biblioteca-prompts-lexa) o se pida producir el análisis mismo (aliado-analisis)."
---

# Aliado Prompts

Versión 0.1. Estado de prueba: sin probar.

## Cómo usar

1. Identifica la necesidad en la tabla y entrega el prompt completo, con la instrucción base antes.
2. Llena los corchetes con lo que el abogado ya haya informado. Deja en corchetes lo que falte y dilo.
3. Antes de pegar datos de un asunto, se eliminan nombres, identificaciones, radicados y datos sensibles, o se confirma que la herramienta y la autorización del titular permiten tratarlos (Ley 1581 de 2012).

| Necesidad | Prompt |
|---|---|
| Aclarar el problema | 1. Compañero de pensamiento |
| Encontrar fallas | 2. Crítico implacable |
| Trazar la ruta a una meta | 3. Ingeniero inverso |
| Mejorar un trabajo | 4. Simulador de expertos |
| Elegir entre opciones | 5. Arquitecto de decisiones |
| Buscar negocio | 6. Cazador de oportunidades |
| Aprender | 7. Acelerador de aprendizaje |
| Sostener un hábito | 8. Constructor de sistemas |
| Sacar provecho a un texto | 9. Extractor de conocimiento |
| Ejecutar | 10. Asesor estratégico |

Para una decisión importante: 1, 5, 2 y 10, en ese orden.

## Instrucción base

> Responde en español claro y directo. Separa hechos, inferencias y supuestos. No inventes datos, cifras, normas ni fuentes, y marca lo que no puedas verificar. Si falta información decisiva, pídela antes de concluir. Presenta primero la conclusión y después las razones, los riesgos y las acciones.

## Prompts

### 1. Compañero de pensamiento

> Antes de responder, explica en una frase qué problema crees que intento resolver. Hazme las tres preguntas cuya respuesta más cambiaría tu recomendación y espera mis respuestas. Mi pregunta es: [pregunta].

### 2. Crítico implacable

> Evalúa esta idea sin buscar complacerme: [idea]. Su objetivo es [objetivo]. Identifica hasta cinco debilidades ordenadas por gravedad, los supuestos sin prueba y lo que podría hacerla fracasar. Para cada punto, propone cómo comprobarlo o corregirlo. Termina indicando si conviene seguir, ajustar o descartar.

### 3. Ingeniero inverso

> Quiero lograr [resultado medible] antes de [fecha]. Hoy estoy en [situación] y cuento con [recursos]. Trabaja desde el resultado hacia atrás e identifica hitos, decisiones, habilidades, herramientas y dependencias. Entrega la ruta más corta que sea realista, su principal cuello de botella y lo que debo hacer esta semana.

### 4. Simulador de expertos

> Actúa como un especialista con amplia experiencia en [campo]. Así trabajo hoy: [descripción o muestra]. Señala mis errores, qué haría distinto el especialista, con qué criterio decidiría y un ejemplo aplicado a mi caso. Prioriza las tres mejoras de mayor efecto.

### 5. Arquitecto de decisiones

> Debo decidir entre [opción A] y [opción B]. Mis prioridades, en orden, son [prioridades] y no puedo asumir [límites]. Compara en una matriz con criterios ponderados, riesgos, costo de oportunidad, reversibilidad y efectos a largo plazo. Incluye no hacer nada o una tercera opción si tiene sentido. Recomienda una e indica qué dato cambiaría la decisión.

### 6. Cazador de oportunidades

> Analiza [sector, habilidad o negocio] en [país o ciudad]. Identifica diez oportunidades poco atendidas. Para cada una indica el problema, el cliente que pagaría, la evidencia disponible, la competencia, la inversión inicial, el riesgo y una prueba de bajo costo para validarla en quince días. Señala cuáles son solo hipótesis.

### 7. Acelerador de aprendizaje

> Quiero dominar [habilidad]. Mi nivel es [nivel], dispongo de [horas por semana] y debo aplicarla en [situación] antes de [fecha]. Diseña un plan semanal con práctica deliberada, recuerdo activo, repetición espaciada y un proyecto real. Indica qué aprender primero, cómo medir el avance y qué puedo omitir.

### 8. Constructor de sistemas

> Quiero lograr [meta medible] antes de [fecha]. Mi rutina es [rutina] y me frenan [obstáculos]. Diseña un sistema repetible con acciones diarias, disparadores, puntos de control e indicadores. Incluye qué hacer si fallo un día y una revisión semanal de quince minutos.

### 9. Extractor de conocimiento

> Analiza el documento adjunto para [finalidad]. Entrega las ideas principales con su ubicación en el texto, los supuestos implícitos, las debilidades del argumento, las lecciones contraintuitivas y tres acciones aplicables esta semana. Distingue lo que dice el autor de lo que tú infieres.

### 10. Asesor estratégico

> Mi situación es [contexto], mi meta es [meta], mi plazo es [plazo] y mis recursos y restricciones son [detalle]. Identifica las tres palancas de mayor impacto, lo que debo dejar de hacer y los próximos tres movimientos, con responsable, fecha e indicador. Cuestiona mi plan si existe una alternativa mejor.

## Origen

Versión reescrita y ampliada a partir de una serie de diez prompts publicada en Instagram por missdani.ai.
