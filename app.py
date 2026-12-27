import streamlit as st
from agent import ask_agent

st.set_page_config(page_title="🎯 Agente Monetizador", layout="wide")
st.title("🎯 Tu Agente Monetizador Personal")
st.markdown("*Seguridad alimentaria + farmacovigilancia · El Salvador*")

with st.sidebar:
    st.header("⚡ Acciones rápidas")
    if st.button("🔍 Buscar oportunidades hoy"):
        st.session_state["prompt"] = "Busca 5 oportunidades freelance remotas actuales en seguridad alimentaria o farmacovigilancia aplicables desde El Salvador."
    if st.button("🏥 Buscar regente El Salvador"):
        st.session_state["prompt"] = "Busca ofertas de regente farmacéutico y regente de farmacia en El Salvador ahora mismo, con enlaces de aplicación."
    if st.button("🎬 Generar contenido vibes"):
        st.session_state["prompt"] = "Genera un guion con vibes para un reel sobre farmacovigilancia en redes sociales."
    if st.button("💼 Empaquetar mis servicios"):
        st.session_state["prompt"] = "Ayúdame a empaquetar mis conocimientos en 3 servicios vendibles por hora, sin inversión inicial."

if "messages" not in st.session_state:
    st.session_state["messages"] = []

for m in st.session_state["messages"]:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

if prompt := st.chat_input("¿En qué te ayudo a monetizar hoy?") or st.session_state.get("prompt"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("🧠 Pensando…"):
            answer = ask_agent(prompt)
        st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
    if "prompt" in st.session_state:
        del st.session_state["prompt"]
