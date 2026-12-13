import streamlit as st

st.title("Hello, World!")

with st.chat_message("AI"):
    st.write("Hello there!")

prompt = st.chat_input("Type your message")
if prompt:
    st.write(f"User message: {prompt}")


# streamlit run 01_hello_world.py