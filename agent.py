import re
import streamlit as st
from groq import Groq
from tools import (
    buscar_oportunidades_remotas,
    generar_contenido_vibes,
    empaquetar_servicios,
    redactar_propuesta,
)

SYSTEM_PROMPT = (
    "Eres un asistente experto en monetización, trabajo remoto y consultoría para un "
    "profesional de farmacovigilancia, seguridad alimentaria y regulación sanitaria en El Salvador. "
    "Responde SIEMPRE en español, tono cercano, directo y profesional. Prioriza opciones SIN inversión inicial.\n\n"
    "REGLAS SEGÚN MODALIDAD (si viene indicada como [MODALIDAD: ...]):\n"
    "- Remoto LATAM / Global: enfócate en farmacovigilancia, asuntos regulatorios, medical writing, "
    "calidad/inocuidad remota y consultoría internacional (LinkedIn, Indeed, Upwork, FlexJobs, Remote.co, Talent.com). "
    "NO incluyas bolsas locales de El Salvador como Computrabajo.com.sv u OpcionTrabajo.com.sv.\n"
    "- Freelance / Consultoría: prioriza Upwork, Workana, LinkedIn y prospección directa B2B.\n"
    "- Regencia local (El Salvador): prioriza Computrabajo.com.sv, OpcionTrabajo.com.sv, Tecoloco, BuscoJobs y LinkedIn.\n\n"
    "FORMATO:\n"
    "- Usa listas y negritas. NO uses tablas.\n"
    "- Si recibes resultados reales de búsqueda, preséntalos como lista con enlaces en markdown [Título](URL), "
    "indicando por qué encajan.\n"
    "- Si el dato de búsqueda viene vacío, NO inventes ofertas ni repitas una lista genérica idéntica siempre: "
    "da 4-5 enlaces de búsqueda directa (URLs de búsqueda de LinkedIn, Indeed, Upwork o Computrabajo según la modalidad) "
    "con palabras clave específicas para el pedido, más 2-3 queries exactas para copiar y pegar."
)

def ask_agent(prompt: str, tool_name: str = "none") -> str:
    api_key = st.secrets.get("GROQ_API_KEY")
    if not api_key:
        return "⚠️ Falta GROQ_API_KEY en Settings → Secrets."

    # Quitar el prefijo [MODALIDAD: ...] solo para la búsqueda en DDG
    clean_query = re.sub(r"^\[MODALIDAD:.*?\]\s*", "", prompt).strip()

    # Ejecutar herramienta
    if tool_name == "buscar":
        raw = buscar_oportunidades_remotas(clean_query)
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
        f"DATO/INSTRUCCIÓN DE LA HERRAMIENTA:\n"
        f"{raw if raw else '(búsqueda sin resultados en vivo: genera queries exactas y enlaces de búsqueda filtrados según la modalidad)'}"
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
