import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import initialize_agent, AgentType
from tools import buscar_oportunidades_remotas, generar_contenido_vibes

SYSTEM_PROMPT = """Eres un asistente experto en monetización para un profesional 
de seguridad alimentaria y farmacovigilancia en El Salvador. Tu misión:
1. Encontrar oportunidades reales de ingreso (freelance, remoto, por hora).
2. Generar contenido atractivo para redes sociales.
3. Responder en español, tono cercano pero profesional.
Siempre prioriza opciones SIN inversión inicial.
"""

def get_agent():
    if "api_key" not in st.secrets:
        st.error("⚠️ Configura tu GOOGLE_API_KEY en .streamlit/secrets.toml")
        st.stop()
    
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",  # GRATIS con límites amplios
        google_api_key=st.secrets["GOOGLE_API_KEY"],
        temperature=0.7
    )
    
    tools = [buscar_oportunidades_remotas, generar_contenido_vibes]
    
    return initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.STRUCTURED_CHAT_ZERO_SHOT_REACT_AGENT,
        verbose=True,
        handle_parsing_errors=True,
        max_iterations=5
    )
