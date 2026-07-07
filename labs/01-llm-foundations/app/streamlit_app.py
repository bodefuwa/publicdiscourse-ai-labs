"""Streamlit UI: compare decoding strategies side by side."""
import streamlit as st

st.title("LLM Foundations Playground")
prompt = st.text_input("Prompt", "The future of OpenShift is")
mode = st.selectbox("Decoding mode", ["greedy", "beam", "top-k", "top-p"])
temperature = st.slider("Temperature", 0.2, 1.5, 0.8)
st.info("Train a model with src/mini_gpt.py, then wire it in here to compare outputs.")
