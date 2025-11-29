# frontend/app.py
import streamlit as st
import requests

st.set_page_config(page_title="Sentiment Demo")
st.title("Sentiment Analysis Demo")

API_URL = st.sidebar.text_input("API URL", value="http://localhost:8000")

text = st.text_area("Enter text to analyze", height=120)

if st.button("Predict"):
    if not text.strip():
        st.warning("Enter some text")
    else:
        payload = {"texts": [text]}
        try:
            resp = requests.post(f"{API_URL}/predict", json=payload, timeout=10)
            resp.raise_for_status()
            data = resp.json()
            pred = data.get("predictions", [None])[0]
            proba = data.get("proba")
            st.write("Prediction:", "Positive" if int(pred)==1 else "Negative")
            if proba:
                st.write("Probabilities:", proba[0])
        except Exception as e:
            st.error(f"Request failed: {e}")
