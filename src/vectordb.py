import chromadb
from config import (CHROMA_PATH,COLLECTION_NAME)


client = chromadb.PersistentClient(path=CHROMA_PATH)

try:
    client.delete_collection(COLLECTION_NAME)
except:
    pass

collection = client.get_or_create_collection(COLLECTION_NAME)

def vector_db(chunks, embeddings):
    try:
    
        collection.add(
            ids=[str(i) for i in range(len(chunks))],
            documents=chunks,
            embeddings=embeddings.tolist()
        )

        print("Data Stored Successfully.")
    except Exception as e:
        print(e)