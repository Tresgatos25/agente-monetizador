import streamlit as st
from groq import Groq
from tools import (
    buscar_oportunidades_remotas,
    generar_contenido_vibes,
    empaquetar_servicios,
    redactar_propuesta,
)

SYSTEM_PROMPT = (
    "Eres un asistente experto en monetización para un profesional de seguridad "
    "alimentaria y farmacovigilancia en El Salvador. Responde SIEMPRE en español, "
    "tono cercano pero profesional. Prioriza opciones SIN inversión inicial.\n\n"
    "FORMATO: usa listas y negritas. NO uses tablas. Si te dan dato crudo de búsqueda, "
    "preséntalo como lista con enlaces en markdown [Título](URL). Si el dato crudo está "
    "vacío, NO inventes ofertas: da una lista de 10 plataformas reales donde buscar "
    "(Computrabajo.com.sv, OpcionTrabajo.com.sv, LinkedIn, Indeed, Upwork, FlexJobs, "
    "Remote.co, Workana, Talent.com, Bumeran) + 3 consejos accionables."
)

def ask_agent(prompt: str, tool_name: str = "none") -> str:
    api_key = st.secrets.get("GROQ_API_KEY")
    if not api_key:
        return "⚠️ Falta GROQ_API_KEY en Settings → Secrets."

    # Ejecutar herramienta (solo 'buscar' toca DDG; las demás son instrucciones al modelo)
    if tool_name == "buscar":
        raw = buscar_oportunidades_remotas(prompt)
    elif tool_name == "vibes":
        raw = generar_contenido_vibes(prompt)
    elif tool_name == "servicios":
        raw = empaquetar_servicios(prompt)
    elif tool_name == "propuesta":
        raw = redactar_propuesta(prompt)
    else:
        raw = ""

    client = Groq(api_key=api_key)
    user_msg = (
        f"PEDIDO: {prompt}\n\n"
        f"DATO/INSTRUCCIÓN DE LA HERRAMIENTA:\n{raw if raw else '(sin dato: responde con criterio experto, sin inventar enlaces)'}"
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
