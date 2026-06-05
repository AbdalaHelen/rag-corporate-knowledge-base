from pathlib import Path
import re


def load_document(file_path: str) -> str:
    return Path(file_path).read_text(
        encoding="utf-8"
    )


def chunk_text(text: str):

    sections = re.split(
        r'(?=^##\s)',
        text,
        flags=re.MULTILINE
    )

    chunks = []

    current_chunk = ""

    for section in sections:

        section = section.strip()

        if not section:
            continue

        if len(current_chunk) + len(section) < 1500:
            current_chunk += "\n\n" + section
        else:

            if current_chunk:
                chunks.append(
                    current_chunk.strip()
                )

            current_chunk = section

    if current_chunk:
        chunks.append(
            current_chunk.strip()
        )

    return chunks