import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

import streamlit as st

from app.pdf_utils import extract_text_from_pdf
from app.youtube_utils import get_transcript
from app.rag_utils import create_vector_store, query_vector_store
from app.llm_utils import summarize_text_with_sources, generate_quiz, generate_flashcards

st.set_page_config(page_title="AI Study Buddy", page_icon="🧠")
st.title("🧠 AI Study Buddy")
st.write("Upload a PDF or enter a YouTube link to get simplified explanations, flashcards, and quizzes.")

source_type = st.sidebar.radio("Select Input Type", ["PDF Upload", "YouTube Link"])
pdf_text, youtube_text, source_text = "", "", ""

if source_type == "PDF Upload":
    uploaded_pdf = st.sidebar.file_uploader("Upload PDF", type=["pdf"])
    if uploaded_pdf:
        pdf_text = extract_text_from_pdf(uploaded_pdf)
        source_text = pdf_text
        st.subheader("Preview")
        st.text_area("First 1000 chars", pdf_text[:1000], height=200)

elif source_type == "YouTube Link":
    youtube_url = st.sidebar.text_input("Enter YouTube URL")
    if youtube_url:
        try:
            transcript = get_transcript(youtube_url)
            source_text = transcript
            st.subheader("Preview")
            st.text_area("First 1000 chars", transcript[:1000], height=200)
        except Exception as e:
            st.error(f"Failed to fetch transcript: {e}")

action = st.sidebar.radio("Choose Action", ["Explain Simply", "Generate Flashcards", "Quiz Me"])
custom_query = ""
if action == "Explain Simply":
    custom_query = st.text_input("Ask a question (optional)", "Explain this content simply")

if st.sidebar.button("Run AI 🤖"):
    if not source_text:
        st.error("Please upload a PDF or enter a YouTube link.")
    else:
        with st.spinner("Creating vector store..."):
            vector_store = create_vector_store(source_text)

        with st.spinner("Querying and generating AI output..."):
            query_text = custom_query if custom_query else "Explain this content"
            chunks_with_sources = query_vector_store(vector_store, query_text)

            if action == "Explain Simply":
                summary = summarize_text_with_sources(chunks_with_sources)
                st.subheader("🧾 Explanation with Sources")
                st.write(summary)

            elif action == "Generate Flashcards":
                flashcards = generate_flashcards(chunks_with_sources)
                st.subheader("🗂️ Flashcards")
                st.text_area("Flashcards", flashcards, height=400)

            elif action == "Quiz Me":
                quiz = generate_quiz(chunks_with_sources)
                st.subheader("📝 Quiz")
                st.text_area("Quiz", quiz, height=400)

else:
    st.info("Please upload a PDF or enter a YouTube link.")
