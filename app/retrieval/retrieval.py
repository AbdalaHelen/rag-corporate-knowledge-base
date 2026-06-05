import chromadb

from app.embeddings.embedding import (
    generate_embedding
)

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    name="helm_tech_knowledge_base"
)


def search(
    query: str,
    top_k: int = 3
):

    query_embedding = generate_embedding(
        query
    )

    result = collection.query(
        query_embeddings=[
            query_embedding
        ],
        n_results=top_k
    )

    return result