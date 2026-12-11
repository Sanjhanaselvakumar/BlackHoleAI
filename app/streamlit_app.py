
import streamlit as st

st.set_page_config(
    page_title="BLACKHOLE AI",
    page_icon="🌌",
    layout="centered"
)

st.title("🌌 BLACKHOLE AI")
st.caption("Your scientific assistant for exploring black holes.")

st.divider()

st.write(
    "Ask questions about black holes, event horizons, "
    "gravitational waves and the mysteries of our universe."
)

question = st.chat_input("Ask me anything about black holes...")

if question:
    st.chat_message("user").write(question)

    with st.chat_message("assistant"):
        st.write(
            "Welcome to BLACKHOLE AI! 🖤 "
            "Our scientific knowledge engine is currently being built. "
            "I'll soon be able to answer using trusted research documents."
        )
