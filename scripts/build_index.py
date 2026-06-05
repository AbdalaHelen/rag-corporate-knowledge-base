from pathlib import Path

import chromadb

from app.ingestion.ingestion import (
    load_document,
    chunk_text
)

from app.embeddings.embedding import (
    generate_embedding
)

# =====================
# CHROMADB
# =====================

client = chromadb.PersistentClient(
    path="./chroma_db"
)

# Remove coleção anterior para recriar do zero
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
# CORPUS
# =====================

corpus_folder = Path(
    "data/corpus"
)

total_documents = 0
total_chunks = 0

# Ordena para indexar sempre na mesma sequência
files = sorted(
    corpus_folder.glob("*.md")
)

print()
print(f"Arquivos encontrados: {len(files)}")
print()

# =====================
# INDEXAÇÃO
# =====================

for file_path in files:

    document_id = file_path.stem

    print("=" * 80)
    print(f"INDEXANDO: {document_id}")
    print("=" * 80)

    content = load_document(
        str(file_path)
    )

    chunks = chunk_text(
        content
    )

    print(
        f"Chunks encontrados: {len(chunks)}"
    )

    for i, chunk in enumerate(chunks):

        chunk_id = (
            f"{document_id}_{i:03d}"
        )

        print(
            f"  -> Embedding {chunk_id}"
        )

        embedding = generate_embedding(
            chunk
        )

        collection.add(
            ids=[
                chunk_id
            ],
            documents=[
                chunk
            ],
            embeddings=[
                embedding
            ],
            metadatas=[
                {
                    "document_id": document_id,
                    "source": file_path.name,
                    "chunk_number": i,
                    "chunk_id": chunk_id
                }
            ]
        )

        total_chunks += 1

    total_documents += 1

# =====================
# RESUMO
# =====================

print()
print("=" * 80)
print("INDEXAÇÃO FINALIZADA")
print("=" * 80)

print(
    f"Documentos indexados: {total_documents}"
)

print(
    f"Chunks indexados: {total_chunks}"
)

print(
    f"Registros no ChromaDB: "
    f"{collection.count()}"
)