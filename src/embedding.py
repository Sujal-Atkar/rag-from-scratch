from sentence_transformers import SentenceTransformer
from config import EMBEDDING_MODEL
model = SentenceTransformer(EMBEDDING_MODEL)


def embed(chunks):
    embeddings = model.encode(chunks)

    return embeddings