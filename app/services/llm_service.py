import google.generativeai as genai
from app.config import GEMINI_API_KEY, GEMINI_MODEL

class LLMService:

    def __init__(self):

        genai.configure(api_key=GEMINI_API_KEY)

        self.model = genai.GenerativeModel(GEMINI_MODEL)

    def generate_answer(self, question: str, context: str):

        prompt = f"""
You are a company knowledge assistant.

Use the following context to answer the question.

Context:
{context}

Question:
{question}

Answer clearly and reference the information source if possible.
"""

        response = self.model.generate_content(prompt)

        return response.text