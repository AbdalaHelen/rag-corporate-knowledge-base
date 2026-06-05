from pathlib import Path

def load_document(file_path: str) -> str:
    return Path(file_path).read_text(
        encoding="utf-8"
    )

def chunk_text(
    text: str,
    chunk_size: int = 1000
):
    paragraphs = text.split("\n\n")

    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:

        if len(current_chunk) + len(paragraph) < chunk_size:
            current_chunk += paragraph + "\n\n"
        else:
            chunks.append(current_chunk.strip())
            current_chunk = paragraph + "\n\n"

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks