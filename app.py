from asyncio import run, streams

import streamlit as st

st.title("My First Python Web App")

name = st.text_input("Enter your name")

if name:
    st.write(f"Hello, {name}!")
    </>Bash
    st.write("Welcome to Streamlit!")
