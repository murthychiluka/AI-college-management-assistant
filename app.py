
import streamlit as st

from agent.ai_agent import ask_agent


# Page configuration
st.set_page_config(
    page_title="College AI Assistant",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 College Management AI Assistant")

st.caption("Ask me to add, view, update or delete student records.")


# Initialize conversation memory
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous conversation
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Accept new user message
if prompt := st.chat_input("How can I help you?"):

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                response = ask_agent(
                    st.session_state.messages
                )

                st.markdown(response)

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")
