from __future__ import annotations

import streamlit as st
from openai import OpenAI

from pdpl_assistant.config import load_settings
from pdpl_assistant.export import chat_to_text
from pdpl_assistant.llm import PDPLChatClient
from pdpl_assistant.prompts import SYSTEM_PROMPT

st.set_page_config(page_title="KSA PDPL Assistant", page_icon="🛡️")
st.title("KSA PDPL Assistant")
st.caption("Making KSA Personal Data Protection Law compliance easier.")


@st.cache_resource
def get_chat_client() -> PDPLChatClient:
    settings = load_settings(secrets=st.secrets)
    openai_client = OpenAI(api_key=settings.openai_api_key)
    return PDPLChatClient(
        openai_client=openai_client,
        model=settings.openai_model,
        instructions=SYSTEM_PROMPT,
    )


if "messages" not in st.session_state:
    st.session_state.messages = []
if "previous_response_id" not in st.session_state:
    st.session_state.previous_response_id = None


with st.sidebar:
    st.header("Chat")
    if st.button("Clear chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.previous_response_id = None
        st.rerun()
    if st.session_state.messages:
        st.download_button(
            "Export chat (.txt)",
            data=chat_to_text(st.session_state.messages),
            file_name="pdpl-chat.txt",
            mime="text/plain",
            use_container_width=True,
        )

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask about KSA PDPL..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"), st.spinner("Thinking..."):
        client = get_chat_client()
        turn = client.send(prompt, previous_response_id=st.session_state.previous_response_id)
        st.session_state.previous_response_id = turn.response_id
        st.markdown(turn.text)

    st.session_state.messages.append({"role": "assistant", "content": turn.text})
