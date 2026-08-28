from pathlib import Path

import chromadb

from app.ingestion.ingestion import (
    load_document,
    chunk_text
)

from app.embeddings.embedding import (
    generate_embedding
)


# ==================================================
# CHROMADB
# ==================================================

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


# ==================================================
# CORPUS
# ==================================================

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

print(
    f"Arquivos encontrados: {len(files)}"
)

print()


# ==================================================
# INDEXAÇÃO
# ==================================================

for file_path in files:

    # ==================================================
    # ID DO DOCUMENTO
    # ==================================================

    filename = file_path.stem

    # O ID será o primeiro trecho do nome do arquivo.
    #
    # Exemplos:
    #
    # P01
    # P02 

    if filename.startswith("FAQ RH"):
        document_id = "FAQ RH"

    elif filename.startswith("FAQ TI"):
        document_id = "FAQ TI"

    elif filename.startswith("FAQ Financeiro"):
        document_id = "FAQ Financeiro"

    elif filename.startswith("PR01"):
        document_id = "PR01"

    else:
        document_id = filename.split(" – ")[0]

    print(
        "=" * 80
    )

    print(
        f"INDEXANDO: {document_id}"
    )

    print(
        f"Arquivo: {file_path.name}"
    )

    print(
        "=" * 80
    )


    # ==================================================
    # CARREGA DOCUMENTO
    # ==================================================

    content = load_document(
        str(file_path)
    )


    # ==================================================
    # CHUNKING
    # ==================================================

    chunks = chunk_text(
        content
    )

    print(
        f"Chunks encontrados: {len(chunks)}"
    )


    # ==================================================
    # INDEXAÇÃO DOS CHUNKS
    # ==================================================

    for i, chunk in enumerate(chunks):

        chunk_id = (
            f"{document_id}_{i:03d}"
        )

        print(
            f"  -> Embedding {chunk_id}"
        )


        # ==================================================
        # EMBEDDING
        # ==================================================

        embedding = generate_embedding(
            chunk
        )


        # ==================================================
        # CHROMADB
        # ==================================================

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


# ==================================================
# RESUMO
# ==================================================

print()

print(
    "=" * 80
)

print(
    "INDEXAÇÃO FINALIZADA"
)

print(
    "=" * 80
)

print(
    f"Documentos indexados: "
    f"{total_documents}"
)

print(
    f"Chunks indexados: "
    f"{total_chunks}"
)

print(
    f"Registros no ChromaDB: "
    f"{collection.count()}"
)