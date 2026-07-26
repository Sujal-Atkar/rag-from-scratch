from config import CHUNK_SIZE
def chunk_text(text: str, chunk_size = CHUNK_SIZE):
    chunks = []

    for i in range(0, len(text), chunk_size):
        chunk = text[i:i + chunk_size]
        chunks.append(chunk)

    return chunks