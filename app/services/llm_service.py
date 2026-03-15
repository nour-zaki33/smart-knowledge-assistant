from groq import Groq
from app.config import GROQ_API_KEY

class LLMService:

    def __init__(self):
        self.client = Groq(api_key=GROQ_API_KEY)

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

        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content