from dotenv import load_dotenv
from google import genai

import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)


def generate_answer(
    question: str,
    context: str
):

    prompt = f"""
Você é um assistente corporativo da Helm Tech.

Use SOMENTE o contexto fornecido.

Não invente informações.

Se a resposta não estiver presente
no contexto, responda:

"Não encontrei essa informação na base de conhecimento."

CONTEXTO:
{context}

PERGUNTA:
{question}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text