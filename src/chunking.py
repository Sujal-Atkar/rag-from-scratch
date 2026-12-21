
import re

from config import CHUNK_SIZE, CHUNK_OVERLAP


def chunk_text(text: str, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid overlap")

    # Step 1: Split document into paragraphs
    paragraphs = re.split(r"\n\s*\n", text.strip())

    # Step 2: Split paragraphs into sentences
    sentences = []

    for paragraph in paragraphs:
        parts = re.split(r"(?<=[.!?])\s+", paragraph.strip())

        sentences.extend(part for part in parts if part)

    # Step 3: Build chunks
    chunks = []
    current_chunk = ""

    for sentence in sentences:

        # Handle sentences larger than chunk size
        if len(sentence) > chunk_size:

            if current_chunk:
                chunks.append(current_chunk)
                current_chunk = ""

            for i in range(0, len(sentence), chunk_size):
                chunks.append(sentence[i:i + chunk_size])

            continue

        # Check whether sentence fits
        if len(current_chunk) + len(sentence) + 1 <= chunk_size:

            if current_chunk:
                current_chunk += " " + sentence
            else:
                current_chunk = sentence

        else:

            chunks.append(current_chunk)

            # Preserve some previous context
            current_chunk = current_chunk[-overlap:] + " " + sentence

    # Step 4: Add remaining text
    if current_chunk:
        chunks.append(current_chunk)

    return chunks
