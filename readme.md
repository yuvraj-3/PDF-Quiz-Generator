# 📚 AI PDF Quiz Generator

An AI-powered application that generates multiple-choice questions from PDF documents using Google's Gemini API.

## Features

- Upload a PDF
- Generate AI-powered MCQs
- Interactive quiz interface
- Instant score calculation

## Tech Stack

- Python
- Streamlit
- Gemini API
- LlamaIndex
- PyMuPDF

## Installation

1. Clone the repository.
2. Install dependencies.

```bash
pip install -r requirements.txt
```

3. Create a `.env` file.

```text
GEMINI_API_KEY=your_api_key
```

4. Run the application.

```bash
streamlit run app.py
```

## Project Structure

```
PDF_QUIZ_GENERATOR/
│
├── app.py
├── generator.py
├── requirements.txt
├── .env.example
└── README.md
```

## Author

**Yuvraj Kumar Singh**