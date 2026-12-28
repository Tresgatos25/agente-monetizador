import streamlit as st
from agent import ask_agent

st.set_page_config(page_title="🎯 Agente Monetizador", layout="wide")
st.title("🎯 Tu Agente Monetizador Personal")
st.markdown("*Farmacovigilancia + Seguridad alimentaria + Regulación · El Salvador*")

if "messages" not in st.session_state:
    st.session_state["messages"] = []
if "tool" not in st.session_state:
    st.session_state["tool"] = "buscar"
if "hint" not in st.session_state:
    st.session_state["hint"] = "¿Qué oportunidad o propuesta quieres trabajar hoy?"

with st.sidebar:
    st.header("🎯 Modalidad")
    modalidad = st.radio(
        "Enfoque actual:",
        [
            "Remoto LATAM / Global",
            "Freelance / Consultoría",
            "Regencia local (El Salvador)",
        ],
        index=0,
    )

    st.divider()
    st.header("⚡ Acciones rápidas")
    if st.button("🔍 Buscar oportunidades", use_container_width=True):
        st.session_state["tool"] = "buscar"
        st.session_state["hint"] = "Ej: 'farmacovigilancia remoto', 'medical writer', 'consultoría BPM'."
    if st.button("📧 Evaluar oferta y redactar propuesta", use_container_width=True):
        st.session_state["tool"] = "propuesta"
        st.session_state["hint"] = "Pega aquí el link o el TEXTO completo de la vacante."
    if st.button("💼 Empaquetar mis servicios", use_container_width=True):
        st.session_state["tool"] = "servicios"
        st.session_state["hint"] = "Ej: 'auditoría de farmacovigilancia o capacitación SRS'."
    if st.button("🎬 Generar contenido vibes", use_container_width=True):
        st.session_state["tool"] = "vibes"
        st.session_state["hint"] = "Escribe el tema del reel (ej: 'reacciones adversas a AINEs')."

    st.divider()
    st.caption(f"Modo activo: **{st.session_state['tool']}**")
    if st.button("🗑️ Limpiar conversación", use_container_width=True):
        st.session_state["messages"] = []
        st.rerun()

for m in st.session_state["messages"]:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

if prompt := st.chat_input(st.session_state["hint"]):
    tool = st.session_state["tool"]
    prompt_con_contexto = f"[MODALIDAD: {modalidad}]\n{prompt}"

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("🧠 Analizando…"):
            answer = ask_agent(prompt_con_contexto, tool)
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
