import chromadb
from sentence_transformers import SentenceTransformer
from config import (EMBEDDING_MODEL,
                    CHROMA_PATH,
                    COLLECTION_NAME,
                    TOP_K)
client = chromadb.PersistentClient(path = CHROMA_PATH)

collection =  client.get_collection(COLLECTION_NAME)

model = SentenceTransformer(EMBEDDING_MODEL)

def retrieve(query,top_k = TOP_K):
    try: 
        query_embedding = model.encode(query)

        results = collection.query(
            query_embeddings = [query_embedding.tolist()],
            n_results = top_k
        )

        return results["documents"][0]
    except Exception as e:
        print(e)
