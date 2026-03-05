import streamlit as st
import google.generativeai as genai
import os

st.set_page_config(page_title="AI Quiz Maker", page_icon="📝")

st.title("📝 AI Quiz Generator")
st.markdown("Upload a PDF to generate a custom quiz using Gemini AI.")

# Sidebar for API Key
with st.sidebar:
    st.header("Settings")
    api_key = st.text_input("Enter Gemini API Key", type="password")
    st.info("Get your key at [aistudio.google.com](https://aistudio.google.com/)")

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')

    uploaded_file = st.file_uploader("Upload your Study Material (PDF)", type="pdf")

    if uploaded_file:
        if st.button("Generate 5 Questions"):
            with st.spinner("Gemini is reading your PDF..."):
                # Save temp file
                with open("temp.pdf", "wb") as f:
                    f.write(uploaded_file.getbuffer())
                
                # Upload to Gemini
                pdf_data = genai.upload_file("temp.pdf")
                
                # Request Quiz
                prompt = "Create a 5-question multiple choice quiz based on this PDF. Include the correct answers and brief explanations."
                response = model.generate_content([pdf_data, prompt])
                
                st.subheader("Generated Quiz")
                st.write(response.text)
                
                # Cleanup
                os.remove("temp.pdf")
else:
    st.warning("Please enter your API Key in the sidebar to start.")
