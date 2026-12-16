# main.py

import streamlit as st
from agent import run_conversation

st.set_page_config(page_title="Stock Agent with HiTL", page_icon="📈")

st.title("📈 Stock Assistant (Human-in-the-Loop)")
st.caption("Ask about stock prices or request to buy — human approval will be required.")

# Session State
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.chat_input("Ask something like: What is MSFT price?")

if user_input:
    with st.spinner("Thinking..."):
        state = run_conversation(user_input)
        st.session_state.chat_history.append(("user", user_input))

        # If tool requested interrupt
        if "__interrupt__" in state:
            approval_msg = state["__interrupt__"]
            st.session_state.chat_history.append(("bot", approval_msg))

            decision = st.radio("Approve Action?", ["Yes", "No"], key="decision_radio")
            if st.button("Submit Decision"):
                resume_state = run_conversation(None, decision.lower())
                st.session_state.chat_history.append(("bot", resume_state['messages'][-1].content))
        else:
            st.session_state.chat_history.append(("bot", state['messages'][-1].content))

# Display chat
for role, msg in st.session_state.chat_history:
    with st.chat_message(role):
        st.markdown(msg)
