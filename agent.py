import streamlit as st
import json
from groq import Groq
from tools import buscar_oportunidades_remotas, generar_contenido_vibes

SYSTEM_PROMPT = (
    "Eres un asistente experto en monetización para un profesional de seguridad "
    "alimentaria y farmacovigilancia en El Salvador. Prioriza opciones SIN inversión "
    "inicial. Responde siempre en español, tono cercano pero profesional."
)

FUNCS = {
    "buscar_oportunidades": buscar_oportunidades_remotas,
    "generar_contenido_vibes": generar_contenido_vibes,
}

TOOLS = [
    {"type": "function", "function": {
        "name": "buscar_oportunidades",
        "description": "Busca oportunidades freelance/remotas de seguridad alimentaria o farmacovigilancia.",
        "parameters": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]},
    }},
    {"type": "function", "function": {
        "name": "generar_contenido_vibes",
        "description": "Genera un guion con vibes para redes sociales sobre un tema.",
        "parameters": {"type": "object", "properties": {"tema": {"type": "string"}}, "required": ["tema"]},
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
            # Si no hay tool_calls, devolvemos la respuesta final
            if not msg.tool_calls:
                return msg.content or "Sin respuesta."
            # Construimos el mensaje assistant MANUALMENTE (sin campo 'annotations')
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
            # Ejecutamos cada tool call y añadimos la respuesta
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
