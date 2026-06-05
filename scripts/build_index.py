from app.ingestion.ingestion import (
    load_document,
    chunk_text
)

content = load_document(
    "data/corpus/P01.md"
)

chunks = chunk_text(content)

print(f"Total de chunks: {len(chunks)}")

for i, chunk in enumerate(chunks[:3]):
    print()
    print(f"CHUNK {i}")
    print(chunk[:200])