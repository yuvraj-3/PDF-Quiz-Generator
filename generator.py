import os
import json
import fitz

from dotenv import load_dotenv
from llama_index.llms.gemini import Gemini


# Load environment variables
load_dotenv()

# Get Gemini API Key
api_key = os.getenv("GEMINI_API_KEY")

# Create Gemini model
llm = Gemini(
    model="models/gemini-2.5-flash",
    api_key=api_key
)


def generate_quiz(pdf_path):

    print("Opening PDF...")

    # Open PDF
    pdf = fitz.open(pdf_path)

    # Read every page
    text = ""

    for page in pdf:
        text += page.get_text()

    print("PDF Loaded Successfully!")

    # Prompt
    prompt = f"""
You are an AI Quiz Generator.

Read the document carefully.

Generate exactly 10 MCQs.

Return ONLY valid JSON.

Do NOT write explanations.

Do NOT use markdown.

Output format:

[
    {{
        "question":"...",
        "option_a":"...",
        "option_b":"...",
        "option_c":"...",
        "option_d":"...",
        "answer":"A"
    }}
]

Document:

{text[:15000]}
"""

    print("Generating Quiz...")

    # Generate response
    response = llm.complete(prompt)

    # Convert response to string
    quiz = str(response)

    # Remove markdown if Gemini returns it
    quiz = quiz.replace("```json", "")
    quiz = quiz.replace("```", "")

    # Convert JSON string to Python list
    quiz = json.loads(quiz)

    # Retur quiz to app.py
    return quiz