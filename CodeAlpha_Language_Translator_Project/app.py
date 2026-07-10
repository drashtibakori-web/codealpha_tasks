import streamlit as st
from deep_translator import GoogleTranslator
import pyperclip

# Page Configuration
st.set_page_config(page_title="Language Translator", layout="centered")

st.title("Language Translation Tool")
st.write("Translate text between multiple languages easily.")

# Session State
if "translated_text" not in st.session_state:
    st.session_state["translated_text"] = ""

if "history" not in st.session_state:
    st.session_state["history"] = []

if "source_lang" not in st.session_state:
    st.session_state["source_lang"] = "en"

if "target_lang" not in st.session_state:
    st.session_state["target_lang"] = "hi"

# Languages
languages = {
    "English": "en",
    "Hindi": "hi",
    "Gujarati": "gu",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Auto Detect": "auto"
}

# Input
text_input = st.text_area("Enter text to translate:")

# Language Selection
col1, col2 = st.columns(2)

with col1:
    st.session_state["source_lang"] = st.selectbox(
        "Source Language",
        options=list(languages.values()),
        format_func=lambda x: list(languages.keys())[list(languages.values()).index(x)],
        index=list(languages.values()).index(st.session_state["source_lang"])
    )

with col2:
    st.session_state["target_lang"] = st.selectbox(
        "Target Language",
        options=list(languages.values()),
        format_func=lambda x: list(languages.keys())[list(languages.values()).index(x)],
        index=list(languages.values()).index(st.session_state["target_lang"])
    )

# Buttons
col3, col4, col5, col6, col7 = st.columns(5)

# Translate
with col3:
    if st.button("Translate"):
        if text_input.strip() == "":
            st.warning("Please enter text.")
        else:
            try:
                source = st.session_state["source_lang"]
                target = st.session_state["target_lang"]

                translated = GoogleTranslator(
                    source=source,
                    target=target
                ).translate(text_input)

                st.session_state["translated_text"] = translated

                st.session_state["history"].append({
                    "original": text_input,
                    "translated": translated,
                    "source": source,
                    "target": target
                })

            except Exception as e:
                st.error(f"Error: {e}")

# Swap
with col4:
    if st.button("Swap Languages"):
        st.session_state["source_lang"], st.session_state["target_lang"] = (
            st.session_state["target_lang"],
            st.session_state["source_lang"]
        )
        st.rerun()

# Copy
with col5:
    if st.button("Copy Result"):
        if st.session_state["translated_text"]:
            pyperclip.copy(st.session_state["translated_text"])
            st.success("Copied Successfully")
        else:
            st.warning("No Translation Available")

# Clear History
with col6:
    if st.button("Clear History"):
        st.session_state["history"] = []
        st.success("History Cleared")

# Download
with col7:
    if st.session_state["translated_text"]:
        st.download_button(
            label="Download .txt",
            data=st.session_state["translated_text"],
            file_name="translation.txt",
            mime="text/plain"
        )

# Output (No HTML)
if st.session_state["translated_text"]:
    st.subheader("Translated Text")
    st.text_area(
        "Result",
        st.session_state["translated_text"],
        height=120
    )

# History
st.subheader("Translation History")

for item in st.session_state["history"]:
    st.write("Original:", item["original"])
    st.write(
        f"Translated ({item['source']} → {item['target']}): {item['translated']}"
    )
    st.write("-----------------------------------")
    
# Footer
st.markdown("---")
st.caption("Developed by Drashti | CodeAlpha Internship Project")