import streamlit as st
import json
from groq import Groq
from tools import (
    buscar_oportunidades_remotas,
    generar_contenido_vibes,
    buscar_regente_el_salvador,
)

SYSTEM_PROMPT = (
    "Eres un asistente experto en monetización para un profesional de seguridad "
    "alimentaria,farmacia y farmacovigilancia en El Salvador. Prioriza opciones SIN inversión "
    "inicial. Responde siempre en español, tono cercano pero profesional. "
    "Cuando uses buscar_regente_el_salvador, presenta las ofertas como lista clara con enlaces."
)

FUNCS = {
    "buscar_oportunidades": buscar_oportunidades_remotas,
    "generar_contenido_vibes": generar_contenido_vibes,
    "buscar_regente_el_salvador": buscar_regente_el_salvador,
}

TOOLS = [
    {"type": "function", "function": {
        "name": "buscar_oportunidades",
        "description": "Busca oportunidades freelance/remotas de seguridad alimentaria, farmacia o farmacovigilancia.",
        "parameters": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]},
    }},
    {"type": "function", "function": {
        "name": "generar_contenido_vibes",
        "description": "Genera un guion con vibes para redes sociales sobre un tema.",
        "parameters": {"type": "object", "properties": {"tema": {"type": "string"}}, "required": ["tema"]},
    }},
    {"type": "function", "function": {
        "name": "buscar_regente_el_salvador",
        "description": "Busca ofertas de regente farmacéutico / regente de farmacia en El Salvador con enlaces de aplicación.",
        "parameters": {"type": "object", "properties": {"query": {"type": "string"}}, "required": []},
    }},
]

def ask_agent(prompt: str) -> str:
    api_key = st.secrets.get("GROQ_API_KEY")
    if not api_key:
        return "⚠️ Falta GROQ_API_KEY en Streamlit Cloud → Settings → Secrets."
    client = Groq(api_key=api_key)
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": prompt},
    ]
    try:
        for _ in range(5):
            resp = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=messages,
                tools=TOOLS,
            )
            msg = resp.choices[0].message
            if not msg.tool_calls:
                return msg.content or "Sin respuesta."
            # Construir mensaje assistant MANUAL (sin 'annotations' → evita el 400)
            assistant_msg = {
                "role": "assistant",
                "content": msg.content or "",
                "tool_calls": [
                    {
                        "id": tc.id,
                        "type": "function",
                        "function": {"name": tc.function.name, "arguments": tc.function.arguments},
                    }
                    for tc in msg.tool_calls
                ],
            }
            messages.append(assistant_msg)
            for tc in msg.tool_calls:
                fn = FUNCS.get(tc.function.name)
                args = json.loads(tc.function.arguments or "{}")
                res = fn(**args) if fn else "Herramienta desconocida"
                messages.append({
                    "role": "tool",
                    "tool_call_id": tc.id,
                    "content": res,
                })
        return "Límite de iteraciones alcanzado."
    except Exception as e:
        return f"Error del agente: {e}"
