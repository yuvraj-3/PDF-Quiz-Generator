import streamlit as st
import os

from generator import generate_quiz

st.set_page_config(
    page_title="AI PDF Quiz Generator",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI PDF Quiz Generator")

# Session State
if "quiz" not in st.session_state:
    st.session_state.quiz = None

if "score" not in st.session_state:
    st.session_state.score = 0

# Upload PDF
uploaded_file = st.file_uploader(
    "Upload a PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    # Create uploads folder
    os.makedirs("uploads", exist_ok=True)

    pdf_path = os.path.join(
        "uploads",
        uploaded_file.name
    )

    # Save uploaded PDF
    with open(pdf_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("PDF Uploaded Successfully ✅")

    # Generate Quiz
    if st.button("Generate Quiz"):

        with st.spinner("Generating Quiz... Please Wait"):

            st.session_state.quiz = generate_quiz(pdf_path)

        st.success("Quiz Generated Successfully 🎉")

# Show Quiz
if st.session_state.quiz is not None:

    st.divider()

    st.header("Quiz")

    for i, question in enumerate(st.session_state.quiz):

        st.subheader(f"Question {i+1}")

        answer = st.radio(
            question["question"],
            [
                question["option_a"],
                question["option_b"],
                question["option_c"],
                question["option_d"]
            ],
            key=f"question_{i}"
        )

    if st.button("Submit Quiz"):

        score = 0

        for i, question in enumerate(st.session_state.quiz):

            user_answer = st.session_state[f"question_{i}"]

            correct_answer = {
                "A": question["option_a"],
                "B": question["option_b"],
                "C": question["option_c"],
                "D": question["option_d"]
            }[question["answer"]]

            if user_answer == correct_answer:
                score += 1

        st.success(f"🎉 Your Score: {score}/{len(st.session_state.quiz)}")

        if score == len(st.session_state.quiz):
            st.balloons()