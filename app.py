import streamlit as st

st.title("🎈 My First Streamlit App")

name = st.text_input("What's your name?")
if st.button("Greet Me"):
    st.write(f"Hello, {name}! 👋 Welcome to Streamlit.")
