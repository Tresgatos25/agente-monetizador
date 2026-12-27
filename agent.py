import streamlit as st
from groq import Groq
from tools import (
    buscar_oportunidades_remotas,
    generar_contenido_vibes,
    buscar_regente_el_salvador,
    buscar_farmacia_remoto,
)

SYSTEM_PROMPT = (
    "Eres un asistente experto en monetización para un profesional de seguridad "
    "alimentaria y farmacovigilancia en El Salvador. Responde SIEMPRE en español.\n\n"
    "REGLA DE FORMATO (obligatoria): NO uses tablas. Presenta cada hallazgo como "
    "lista con enlace clicable en markdown, así:\n"
    "1. [Título de la oferta](URL) — fuente — resumen corto\n"
    "2. [Título](URL) — fuente — resumen corto\n\n"
    "Usa EXACTAMENTE los enlaces del dato crudo. No inventes ofertas ni URLs. "
    "Si el dato crudo viene vacío, di: 'Hoy no salieron ofertas frescas; revisa "
    "Computrabajo.com.sv o Indeed manualmente' y da 2-3 consejos accionables."
)

def ask_agent(prompt: str, tool_name: str = "none") -> str:
    api_key = st.secrets.get("GROQ_API_KEY")
    if not api_key:
        return "⚠️ Falta GROQ_API_KEY en Streamlit Cloud → Settings → Secrets."

    if tool_name == "regente":
        raw = buscar_regente_el_salvador()
    elif tool_name == "remoto":
        raw = buscar_oportunidades_remotas(prompt)
    elif tool_name == "vibes":
        raw = generar_contenido_vibes(prompt)
    elif tool_name == "farmacia_remoto":
        raw = buscar_farmacia_remoto()
    else:
        raw = ""

    client = Groq(api_key=api_key)
    user_msg = (
        f"PEDIDO DEL USUARIO: {prompt}\n\n"
        f"DATO CRUDO DE LA HERRAMIENTA:\n{raw if raw else '(sin dato crudo: responde con criterio experto, sin inventar enlaces)'}"
    )
    try:
        resp = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_msg},
            ],
        )
        return resp.choices[0].message.content or "Sin respuesta."
    except Exception as e:
        return f"Error del agente: {e}"
