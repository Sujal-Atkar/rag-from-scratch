
import chromadb
from chromadb.api.types import Metadata

from config import CHROMA_PATH, COLLECTION_NAME


client = chromadb.PersistentClient(path=CHROMA_PATH)

collection = client.get_or_create_collection(COLLECTION_NAME)


def vector_db(chunks, embeddings):
    if len(chunks) != len(embeddings):
        raise ValueError("Number of chunks and embeddings must match")

    ids = [f"chunk_{i:05d}" for i in range(len(chunks))]

    metadatas : list[Metadata] = [
        {"chunk_index": i}
        for i in range(len(chunks))
    ]

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist(),
        metadatas=metadatas 
    )

    print(f"{len(chunks)} chunks stored successfully.")


def reset_collection():
    global collection

    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass

    collection = client.get_or_create_collection(COLLECTION_NAME)

    print("Collection reset successfully.")
