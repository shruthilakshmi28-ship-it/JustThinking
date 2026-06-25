import streamlit as st
from utils import extract_text_from_pdf
from llm import ask_llama

st.set_page_config(page_title="AI Document Q&A", page_icon="📄")

st.title("📄 AI Document Q&A (FREE - Llama3)")

uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file:
    text = extract_text_from_pdf(uploaded_file)
    st.success("✅ Document processed!")
    
    if len(text) > 15000:
        text = text[:15000]  # limit for performance
    
    question = st.text_input("Ask a question about the document")
    
    if question:
        with st.spinner("Thinking..."):
            answer = ask_llama(text, question)
        st.subheader("Answer:")
        st.write(answer)
