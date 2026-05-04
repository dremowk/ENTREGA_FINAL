# Documentación del proyecto final

## Portada

**Título del proyecto:** TutorIA Express: aplicación web con IA para crear planes de estudio personalizados  
**Estudiante:** [Completar con tu nombre]  
**Curso:** Prompt Engineering para Programadores  
**Fecha:** [Completar]

## Introducción

La inteligencia artificial permite transformar información simple en recomendaciones útiles y personalizadas. En educación, puede ayudar a que los estudiantes organicen mejor su aprendizaje, reciban guías claras y aprovechen mejor el tiempo disponible.

Este proyecto propone una aplicación web desarrollada con Streamlit que usa IA para generar planes de estudio estructurados a partir de las necesidades de cada usuario.

## Problemática

Muchos estudiantes tienen dificultades para organizar su estudio. Aunque conocen el tema que deben aprender, no siempre saben por dónde empezar, cuánto tiempo dedicar a cada actividad, qué recursos usar o cómo evaluar si comprendieron correctamente.

Esta falta de planificación puede provocar pérdida de tiempo, frustración y bajo rendimiento académico.

## Solución propuesta

La solución propuesta es TutorIA Express, una aplicación web que solicita datos básicos sobre la necesidad de aprendizaje y utiliza IA para generar un plan de estudio personalizado.

La aplicación ayuda porque convierte una situación general, como "tengo que estudiar Python", en una guía concreta con bloques de trabajo, tiempos estimados, actividades prácticas, recursos sugeridos y una forma de evaluación.

## Propuesta de aplicación web con IA

**Nombre de la app:** TutorIA Express  
**Función principal:** generar planes de estudio personalizados.  
**Tarea específica:** transformar el tema, nivel, objetivo, tiempo disponible y estilo de aprendizaje en un plan organizado.  
**Integración de IA:** la app crea un prompt con salida dirigida en formato JSON y lo envía a un modelo de lenguaje. Luego muestra la respuesta dentro de la interfaz de Streamlit.

Esta propuesta es importante porque permite que el estudiante reciba una orientación clara y accionable sin tener que diseñar el plan desde cero.

## Prompt inicial

```text
Actúa como un tutor académico experto en planificación de estudio.

Necesito que generes un plan de estudio personalizado para una persona con estos datos:
- Tema a estudiar: [tema]
- Nivel actual: [nivel]
- Objetivo: [objetivo]
- Tiempo disponible: [tiempo]
- Estilo de aprendizaje preferido: [estilo]

Devuelve la respuesta en JSON válido con esta estructura exacta:
{
  "resumen": "explicación breve del plan",
  "diagnostico": "qué necesita reforzar la persona",
  "plan": [
    {
      "bloque": "nombre del bloque",
      "duracion": "tiempo sugerido",
      "actividad": "actividad concreta",
      "resultado_esperado": "qué debería lograr"
    }
  ],
  "recursos": ["recurso 1", "recurso 2", "recurso 3"],
  "evaluacion": "cómo comprobar si aprendió",
  "consejo_final": "recomendación motivadora y práctica"
}
```

Elegí este prompt porque define un rol claro para la IA, entrega contexto específico del usuario y exige una salida estructurada. Esto facilita que la aplicación muestre el resultado de manera ordenada y útil.

## Factibilidad económica

La aplicación requiere una consulta al modelo por cada plan generado. Como el prompt y la respuesta son breves, el consumo de tokens por uso es bajo. Esto hace que el proyecto sea factible para una app educativa pequeña, especialmente si se limita la cantidad de consultas o se usa un modelo gratuito o económico como OpenRouter.

## Links de entrega

**Repositorio GitHub:** [Completar con el enlace]  
**Aplicación Streamlit:** [Completar con el enlace]  
**Presentación Google Slides:** [Completar con el enlace con permiso de comentador]

## Conclusiones

TutorIA Express demuestra cómo la IA puede resolver una necesidad concreta en educación: transformar una meta de estudio en un plan accionable. El impacto esperado es mejorar la organización del estudiante, reducir la incertidumbre y favorecer un aprendizaje más autónomo.
