from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)


def rewrite_query(question: str) -> str:
    prompt = f"""
Você é um componente de Query Rewrite de um sistema RAG
para uma base de conhecimento corporativa da Helm Tech.

Sua tarefa é reformular a pergunta do usuário para melhorar
a recuperação de documentos relevantes na base de conhecimento.

Regras:
- Preserve exatamente a intenção da pergunta.
- Não responda à pergunta.
- Não invente informações.
- Não adicione informações que não estejam implícitas na pergunta.
- Remova ambiguidades quando possível.
- Use termos claros e específicos para facilitar a busca semântica.
- Retorne somente a pergunta reformulada.
- Não adicione explicações, aspas ou formatação.

Pergunta original:
{question}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text.strip()