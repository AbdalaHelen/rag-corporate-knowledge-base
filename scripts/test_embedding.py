from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

response = client.models.embed_content(
    model="gemini-embedding-001",
    contents="Posso compartilhar minha senha corporativa?"
)

embedding = response.embeddings[0].values

print(f"Tamanho do vetor: {len(embedding)}")
print(embedding[:10])