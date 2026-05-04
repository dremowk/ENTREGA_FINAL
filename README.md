# TutorIA Express

Aplicación web desarrollada con Streamlit que integra IA para generar planes de estudio personalizados.

## Problema

Muchos estudiantes saben qué tema deben estudiar, pero no saben cómo organizar el tiempo, qué actividades realizar ni cómo comprobar si realmente aprendieron.

## Solución

TutorIA Express recibe el tema, nivel, objetivo, tiempo disponible y estilo de aprendizaje. Con esos datos construye un prompt con salida dirigida y genera un plan con bloques, duración, actividades, recursos y evaluación.

## Ejecutar en local

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Configurar IA real gratuita

La opción más simple para probar gratis es OpenRouter, porque funciona con una API compatible con OpenAI.

En Streamlit Community Cloud, agregar esta variable en `Secrets`:

```toml
OPENROUTER_API_KEY = "tu_api_key"
```

También puedes usar OpenAI si tienes saldo:

```toml
OPENAI_API_KEY = "tu_api_key"
```

Si no se configura ninguna API key, la app funciona en modo demostración para poder revisar la interfaz.

## Despliegue

1. Subir este proyecto a GitHub.
2. Crear una app en Streamlit Community Cloud.
3. Seleccionar el repositorio y el archivo principal `app.py`.
4. Agregar `OPENROUTER_API_KEY` en Secrets.
5. Copiar el enlace público de la app en la documentación final.
