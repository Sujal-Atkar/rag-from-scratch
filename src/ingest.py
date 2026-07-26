from pdf_reader import reader
from chunking import chunk_text
from embedding import embed
from vectordb import vector_db
from config import PDF_PATH

print("Reading PDF...")
full_text = reader(PDF_PATH)

print("Chunking...")
chunks = chunk_text(full_text)

print(f"Total Chunks : {len(chunks)}")

print("Generating Embeddings...")
embeddings = embed(chunks)

print("Storing into ChromaDB...")
vector_db(chunks, embeddings)

print("\nKnowledge Base Created Successfully.")