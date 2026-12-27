import streamlit as st
from agent import ask_agent

st.set_page_config(page_title="🎯 Agente Monetizador", layout="wide")
st.title("🎯 Tu Agente Monetizador Personal")
st.markdown("*Seguridad alimentaria + farmacovigilancia · El Salvador*")

with st.sidebar:
    st.header("⚡ Acciones rápidas")
    if st.button("📧 Redactar propuesta"):
        st.session_state["tool"] = "propuesta"
        st.session_state["hint"] = "Pega aquí el link o el TEXTO de la oferta de regente/farmacia que encontraste."
    if st.button("🎬 Generar contenido vibes"):
        st.session_state["tool"] = "vibes"
        st.session_state["hint"] = "Escribe el tema del reel (ej: 'reacciones adversas a AINEs')."
    if st.button("💼 Empaquetar mis servicios"):
        st.session_state["tool"] = "servicios"
        st.session_state["hint"] = "Describe tu perfil (ej: 'farmacéutico, 5 años en control de calidad')."
    if st.button("🔍 Buscar oportunidades"):
        st.session_state["tool"] = "buscar"
        st.session_state["hint"] = "¿Qué buscas? (ej: 'farmacovigilancia remoto')."

if "messages" not in st.session_state:
    st.session_state["messages"] = []

for m in st.session_state["messages"]:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

placeholder = st.session_state.get("hint", "¿En qué te ayudo a monetizar hoy?")
if prompt := st.chat_input(placeholder):
    tool = st.session_state.get("tool", "none")
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("🧠 Pensando…"):
            answer = ask_agent(prompt, tool)
        st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
    st.session_state.pop("hint", None)
    st.session_state.pop("tool", None)
