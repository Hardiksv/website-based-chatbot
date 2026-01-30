from typing import List, Dict


def chunk_text(
    text: str,
    chunk_size: int = 800,
    overlap: int = 150,
    metadata: Dict = None
) -> List[Dict]:
    """
    Splits text into overlapping chunks with metadata.
    """

    if overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size")

    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk_text = text[start:end]

        chunk_data = {
            "text": chunk_text,
            "metadata": metadata or {}
        }

        chunks.append(chunk_data)

        start = end - overlap

    return chunks
