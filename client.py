import os
import requests
import streamlit as st

# Check for online backend URL, otherwise fallback to local server
if "BACKEND_URL" in st.secrets:
    BACKEND_URL = st.secrets["BACKEND_URL"]
else:
    BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.set_page_config(page_title="Universal AI Translator", page_icon="🌐")
st.title("🌐 Universal AI Language Translator")

language = st.text_input(
    "Enter Target Language:",
    placeholder="Type any language (e.g., Hindi, French, Tamil, Spanish...)",
)
text_to_translate = st.text_area(
    "Enter text to translate:", placeholder="Type your sentence here..."
)

if st.button("Translate", type="primary"):
    if not language.strip():
        st.warning("Please enter a target language.")
    elif not text_to_translate.strip():
        st.warning("Please enter text to translate.")
    else:
        with st.spinner("Translating..."):
            try:
                response = requests.post(
                    f"{BACKEND_URL}/chain/invoke",
                    json={
                        "input": {
                            "language": language,
                            "text": text_to_translate,
                        }
                    },
                )
                if response.status_code == 200:
                    result = response.json()
                    st.success("Translation Complete!")
                    st.info(result.get("output"))
                else:
                    st.error(f"Backend Error: {response.status_code}")
            except Exception as e:
                st.error(
                    f"Could not connect to backend at {BACKEND_URL}. Details: {e}"
                )