
import chromadb
from sentence_transformers import SentenceTransformer

from config import (
    EMBEDDING_MODEL,
    CHROMA_PATH,
    COLLECTION_NAME,
    TOP_K,
    DISTANCE_THRESHOLD
)

client = chromadb.PersistentClient(path=CHROMA_PATH)

collection = client.get_collection(COLLECTION_NAME)

model = SentenceTransformer(EMBEDDING_MODEL)


def retrieve(query, top_k=TOP_K):

    try:
        query_embedding = model.encode(query)

        results = collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=top_k
        )

        documents = results["documents"]
        metadatas = results["metadatas"]
        distances = results["distances"]
        ids = results["ids"]

        if not documents or not documents[0]:
            return []

        if distances is None or not distances[0]:
            return []

        if metadatas is None or ids is None:
            return []

        retrieved_chunks = []

        for i in range(len(documents[0])):

            distance = distances[0][i]

            if distance > DISTANCE_THRESHOLD:
                continue

            retrieved_chunks.append({
                "id": ids[0][i],
                "content": documents[0][i],
                "metadata": metadatas[0][i],
                "distance": distance
            })

        return retrieved_chunks

    except Exception as e:
        print(f"Retrieval error: {e}")
        return []
