import json
import os
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

import streamlit as st


APP_NAME = "TutorIA Express"
MODEL_NAME = "gpt-4o-mini"
OPENROUTER_MODEL_NAME = "openrouter/free"


st.set_page_config(
    page_title=APP_NAME,
    page_icon="📚",
    layout="wide",
)


def get_secret(name: str) -> str:
    """Read a secret from environment variables or Streamlit secrets."""
    env_key = os.getenv(name, "")
    if env_key:
        return env_key

    secrets_paths = [
        Path.cwd() / ".streamlit" / "secrets.toml",
        Path.home() / ".streamlit" / "secrets.toml",
    ]
    if not any(path.exists() for path in secrets_paths):
        return ""

    return st.secrets.get(name, "")


def build_prompt(topic: str, level: str, goal: str, available_time: str, style: str) -> str:
    return f"""
Actúa como un tutor académico experto en planificación de estudio.

Necesito que generes un plan de estudio personalizado para una persona con estos datos:
- Tema a estudiar: {topic}
- Nivel actual: {level}
- Objetivo: {goal}
- Tiempo disponible: {available_time}
- Estilo de aprendizaje preferido: {style}

Devuelve la respuesta en JSON válido con esta estructura exacta:
{{
  "resumen": "explicación breve del plan",
  "diagnostico": "qué necesita reforzar la persona",
  "plan": [
    {{
      "bloque": "nombre del bloque",
      "duracion": "tiempo sugerido",
      "actividad": "actividad concreta",
      "resultado_esperado": "qué debería lograr"
    }}
  ],
  "recursos": ["recurso 1", "recurso 2", "recurso 3"],
  "evaluacion": "cómo comprobar si aprendió",
  "consejo_final": "recomendación motivadora y práctica"
}}

Condiciones:
- Usa lenguaje claro y directo.
- No inventes enlaces web.
- Propón acciones realistas para el tiempo disponible.
- La salida debe ser solamente JSON válido, sin texto adicional.
""".strip()


def demo_response(topic: str, level: str, goal: str, available_time: str, style: str) -> dict[str, Any]:
    return {
        "resumen": (
            f"Plan inicial para estudiar {topic} con nivel {level}, orientado a {goal} "
            f"y adaptado a {available_time}."
        ),
        "diagnostico": (
            "Conviene ordenar el contenido, practicar con ejercicios concretos y cerrar "
            "cada bloque con una verificación breve."
        ),
        "plan": [
            {
                "bloque": "Activación de conocimientos",
                "duracion": "15 minutos",
                "actividad": "Escribir qué sabes del tema y tres dudas principales.",
                "resultado_esperado": "Detectar el punto de partida antes de estudiar.",
            },
            {
                "bloque": "Estudio guiado",
                "duracion": "40 minutos",
                "actividad": f"Revisar conceptos clave de {topic} usando ejemplos simples.",
                "resultado_esperado": "Comprender las ideas principales sin memorizar de forma mecánica.",
            },
            {
                "bloque": "Práctica aplicada",
                "duracion": "35 minutos",
                "actividad": "Resolver ejercicios o crear un mini caso relacionado con el objetivo.",
                "resultado_esperado": "Aplicar el contenido en una situación concreta.",
            },
            {
                "bloque": "Cierre y evaluación",
                "duracion": "20 minutos",
                "actividad": "Responder cinco preguntas y explicar el tema con tus palabras.",
                "resultado_esperado": "Comprobar comprensión y registrar dudas pendientes.",
            },
        ],
        "recursos": [
            "Apuntes de clase o material oficial del curso",
            "Resumen propio de una página",
            "Ejercicios prácticos corregidos",
        ],
        "evaluacion": "Si puedes explicar el tema sin leer y resolver un ejercicio nuevo, el bloque fue comprendido.",
        "consejo_final": f"Como prefieres un estilo {style}, transforma cada sesión en una actividad visible y medible.",
    }


def parse_json_response(content: str) -> dict[str, Any]:
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        start = content.find("{")
        end = content.rfind("}") + 1
        if start >= 0 and end > start:
            return json.loads(content[start:end])
        raise


def post_chat_completion(api_key: str, base_url: str, model: str, prompt: str) -> dict[str, Any]:
    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": "Eres un asistente educativo que responde solo con JSON válido.",
            },
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.4,
        "response_format": {"type": "json_object"},
    }

    request = Request(
        f"{base_url}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost:8501",
            "X-Title": APP_NAME,
        },
        method="POST",
    )

    try:
        with urlopen(request, timeout=60) as response:
            data = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        details = error.read().decode("utf-8", errors="ignore")
        raise RuntimeError(f"La API respondió con error {error.code}: {details}") from error
    except URLError as error:
        raise RuntimeError(f"No se pudo conectar con la API: {error.reason}") from error

    content = data["choices"][0]["message"]["content"]
    return parse_json_response(content)


def call_openai(prompt: str) -> dict[str, Any]:
    openrouter_key = get_secret("OPENROUTER_API_KEY")
    openai_key = get_secret("OPENAI_API_KEY")

    if openrouter_key:
        return post_chat_completion(
            api_key=openrouter_key,
            base_url="https://openrouter.ai/api/v1",
            model=OPENROUTER_MODEL_NAME,
            prompt=prompt,
        )

    if openai_key:
        return post_chat_completion(
            api_key=openai_key,
            base_url="https://api.openai.com/v1",
            model=MODEL_NAME,
            prompt=prompt,
        )

    raise RuntimeError("No se encontró una API key. Se usará el modo demostración.")


def render_plan(result: dict[str, Any]) -> None:
    st.subheader("Resultado generado")
    st.success(result.get("resumen", "Plan generado correctamente."))

    col_a, col_b = st.columns([1, 1])
    with col_a:
        st.markdown("#### Diagnóstico")
        st.write(result.get("diagnostico", "No disponible."))
    with col_b:
        st.markdown("#### Evaluación")
        st.write(result.get("evaluacion", "No disponible."))

    st.markdown("#### Plan de estudio")
    for index, item in enumerate(result.get("plan", []), start=1):
        with st.container(border=True):
            st.markdown(f"**{index}. {item.get('bloque', 'Bloque de estudio')}**")
            st.write(f"Duración: {item.get('duracion', 'A definir')}")
            st.write(item.get("actividad", "Actividad pendiente."))
            st.caption(f"Resultado esperado: {item.get('resultado_esperado', 'A definir')}")

    st.markdown("#### Recursos sugeridos")
    for resource in result.get("recursos", []):
        st.write(f"- {resource}")

    st.info(result.get("consejo_final", "Mantén sesiones cortas y constantes."))


st.markdown(
    """
    <style>
    .main .block-container { padding-top: 2rem; max-width: 1120px; }
    [data-testid="stButton"] button {
        width: 100%;
        border-radius: 8px;
        font-weight: 700;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


st.title(APP_NAME)
st.write(
    "Aplicación web con IA que transforma una necesidad de aprendizaje en un plan de estudio "
    "claro, personalizado y accionable."
)

with st.sidebar:
    st.header("Cómo funciona")
    st.write(
        "El usuario completa sus datos de estudio. La aplicación construye un prompt con salida "
        "dirigida, consulta un modelo de IA y presenta un plan estructurado."
    )
    st.write("Para usar IA real gratis, configura `OPENROUTER_API_KEY` en Streamlit Secrets.")
    st.write("También puedes usar `OPENAI_API_KEY` si prefieres OpenAI.")
    st.divider()
    st.caption("Modo demostración disponible si no hay API key.")


left, right = st.columns([1.1, 0.9])

with left:
    st.subheader("Crea tu plan")
    with st.form("study_form"):
        topic = st.text_input("Tema a estudiar", placeholder="Ejemplo: programación en Python")
        level = st.selectbox("Nivel actual", ["Principiante", "Intermedio", "Avanzado"])
        goal = st.text_area(
            "Objetivo",
            placeholder="Ejemplo: preparar una evaluación, entender funciones y crear ejercicios",
        )
        available_time = st.selectbox(
            "Tiempo disponible",
            ["1 hora", "2 horas", "1 día", "1 semana", "2 semanas"],
        )
        style = st.selectbox(
            "Estilo de aprendizaje",
            ["visual", "práctico", "lectura y resumen", "paso a paso"],
        )
        submitted = st.form_submit_button("Generar plan con IA")

with right:
    st.subheader("Información del producto")
    st.write(
        "TutorIA Express ayuda a estudiantes que no saben cómo organizar su estudio. "
        "La IA convierte datos simples en una guía concreta con bloques, tiempos, actividades, "
        "recursos y evaluación."
    )
    st.write(
        "La respuesta esperada es un JSON validado por la aplicación, lo que permite mostrar "
        "el resultado de forma ordenada dentro de la web."
    )


if submitted:
    if not topic.strip() or not goal.strip():
        st.warning("Completa el tema y el objetivo para generar un plan útil.")
    else:
        prompt = build_prompt(topic, level, goal, available_time, style)
        with st.spinner("Generando plan..."):
            try:
                result = call_openai(prompt)
                st.caption("Respuesta generada con IA real.")
            except Exception as error:
                result = demo_response(topic, level, goal, available_time, style)
                st.caption(f"Modo demostración: {error}")

        render_plan(result)

        with st.expander("Ver prompt inicial usado"):
            st.code(prompt, language="text")
