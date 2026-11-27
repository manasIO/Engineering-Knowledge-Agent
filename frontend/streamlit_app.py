import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Engineering Knowledge Agent",
    page_icon="🤖"
)

st.title("Engineering Knowledge Agent")
st.caption(
    "Ask questions about the engineering documentation."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

def display_sources(sources):
    with st.expander("Sources"):
        for source in sources:
            st.write(
                f"**Source {source['id']}** - "
                f"{source['source']} / "
                f"{source['section']}"
            )

            st.caption(
                f"Vector distance: "
                f"{source['distance']:.4f}"
            )

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
            display_sources(message["sources"])

question = st.chat_input(
    "Ask an engineering question..."
)

if question: 
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try: 
            response = requests.post(
                f"{API_URL}/ask",
                json={"question":question},
                timeout=60
            )

            response.raise_for_status()

            data = response.json()

            answer = data["answer"]
            sources = data["sources"]

            st.markdown(answer)
            display_sources(sources)

            st.caption(
                f"Response time: "
                f"{data['latency_ms']:.0f} ms"
            )

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer,
                "sources": sources
            })
        except requests.RequestException:
            error_message = (
                "Unable to connect to the "
                "Engineering Knowledge Agent API. "
            )

            st.error(error_message)