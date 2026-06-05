import chromadb

from app.ingestion.ingestion import (
    load_document,
    chunk_text
)

from app.embeddings.embedding import (
    generate_embedding
)


# =====================
# CHROMA
# =====================

client = chromadb.PersistentClient(
    path="./chroma_db"
)

try:
    client.delete_collection(
        "helm_tech_knowledge_base"
    )
except Exception:
    pass

collection = client.get_or_create_collection(
    name="helm_tech_knowledge_base"
)


# =====================
# LOAD DOCUMENT
# =====================

content = load_document(
    "data/corpus/P01.md"
)

chunks = chunk_text(content)

print(
    f"Total de chunks: {len(chunks)}"
)


# =====================
# INDEX CHUNKS
# =====================

for i, chunk in enumerate(chunks):

    print(
        f"Gerando embedding do chunk {i:03d}..."
    )

    embedding = generate_embedding(
        chunk
    )

    collection.add(
        ids=[
            f"P01_{i:03d}"
        ],
        documents=[
            chunk
        ],
        embeddings=[
            embedding
        ],
        metadatas=[
            {
                "document_id": "P01",
                "source": "P01.md",
                "chunk_number": i
            }
        ]
    )

    print(
        f"Chunk {i:03d} indexado"
    )


# =====================
# RESULTADO
# =====================

print()
print(
    f"Total armazenado: {collection.count()}"
)