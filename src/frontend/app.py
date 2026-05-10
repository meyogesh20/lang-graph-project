import streamlit as st
import requests
import uuid

API_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(
    page_title="LangGraph RAG Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 LangGraph Production RAG Assistant")

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

# Display chat history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input("Ask your question...")

if prompt:

    # User message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # Assistant response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = requests.post(
                API_URL,
                json={
                    "question": prompt,
                    "thread_id": st.session_state.thread_id
                }
            )

            print("\n========== RESPONSE STATUS  ==========")
            print(response.status_code)

            # print("\n========== RAW RESPONSE TEXT ==========")
            # print(response.text)

            result = response.json()

            # print("\n========== JSON RESPONSE ==========")
            # print(result)

            # print("\n========== RESPONSE TYPE ==========")
            # print(type(result))

            answer = result["answer"]

            # print("\n========== ANSWER ==========")
            # print(answer)

            st.markdown(answer)
        # Sources
        with st.expander("📚 Sources"):

            for source in result["sources"]:
                st.write(source)

        # Retrieved Documents
        with st.expander("📄 Retrieved Documents"):

            for idx, doc in enumerate(result["documents"], start=1):

                st.markdown(f"### Document {idx}")

                st.caption(f"Source: {doc['source']}")

                st.write(doc["content"])

                st.divider()

        # Planner
        with st.expander("🧠 Planner"):
            st.json(result["plan"])

        # Critique
        with st.expander("🔍 Critique"):
            st.json(result["critique"])

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )