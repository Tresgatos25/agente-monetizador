import streamlit as st
from google import genai
from google.genai import types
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

def ask_agent(prompt: str) -> str:
    api_key = st.secrets.get("GOOGLE_API_KEY")
    if not api_key:
        return "⚠️ Falta GOOGLE_API_KEY en Streamlit Cloud → Settings → Secrets."
    client = genai.Client(api_key=api_key)

    tools = [types.Tool(function_declarations=[
        types.FunctionDeclaration(
            name="buscar_oportunidades",
            description="Busca oportunidades freelance/remotas de seguridad alimentaria o farmacovigilancia.",
            parameters=types.Schema(type=types.Type.OBJECT,
                properties={"query": types.Schema(type=types.Type.STRING)},
                required=["query"])),
        types.FunctionDeclaration(
            name="generar_contenido_vibes",
            description="Genera un guion con vibes para redes sociales sobre un tema.",
            parameters=types.Schema(type=types.Type.OBJECT,
                properties={"tema": types.Schema(type=types.Type.STRING)},
                required=["tema"])),
    ])]

    contents = [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]

    try:
        for _ in range(5):
            resp = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=contents,
                config=types.GenerateContentConfig(
                    tools=tools, system_instruction=SYSTEM_PROMPT))
            parts = resp.candidates[0].content.parts
            calls = [p.function_call for p in parts if getattr(p, "function_call", None)]
            if not calls:
                return resp.text or "Sin respuesta."
            contents.append(types.Content(role="model", parts=parts))
            fr = []
            for fc in calls:
                fn = FUNCS.get(fc.name)
                res = fn(**fc.args) if fn else "Herramienta desconocida"
                fr.append(types.Part.from_function_response(name=fc.name, response={"result": res}))
            contents.append(types.Content(role="user", parts=fr))
        return "Límite de iteraciones alcanzado."
    except Exception as e:
        return f"Error del agente: {e}"
