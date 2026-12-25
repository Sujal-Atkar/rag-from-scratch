# 🚀 RAG From Scratch

A Retrieval-Augmented Generation (RAG) application built completely from scratch using **Python**, **ChromaDB**, **Sentence Transformers**, and **Google Gemini**.

Instead of relying on high-level frameworks, this project demonstrates the complete RAG pipeline by implementing every major component step-by-step.

---

## 📌 Features

- 📄 Read and extract text from PDF documents
- ✂️ Split documents into semantic chunks
- 🧠 Generate vector embeddings using Sentence Transformers
- 🗄️ Store embeddings in ChromaDB
- 🔍 Perform semantic similarity search
- 🤖 Generate answers using Google Gemini
- 📚 Prompt engineering for context-aware responses
- 🏗️ Modular project structure following Single Responsibility Principle

---

## 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Core Programming Language |
| PyMuPDF | PDF Text Extraction |
| Sentence Transformers | Text Embeddings |
| ChromaDB | Vector Database |
| Google Gemini | Large Language Model |
| python-dotenv | Environment Variable Management |

---

# 🏛 Architecture

```text
                    ingest.py
                         │
                         ▼
                  Read PDF Document
                         │
                         ▼
                   Extract Text
                         │
                         ▼
                  Text Chunking
                         │
                         ▼
              Generate Embeddings
                         │
                         ▼
                 Store in ChromaDB
```

---

## Query Pipeline

```text
                 User Question
                       │
                       ▼
              Generate Embedding
                       │
                       ▼
             Semantic Search (ChromaDB)
                       │
                       ▼
             Retrieve Relevant Chunks
                       │
                       ▼
                Prompt Construction
                       │
                       ▼
                 Google Gemini
                       │
                       ▼
                  Final Answer
```

---

# 📂 Project Structure

```text
RAG/
│
├── src/
│   ├── app.py
│   ├── ingest.py
│   ├── pdf_reader.py
│   ├── chunking.py
│   ├── embedding.py
│   ├── vectordb.py
│   ├── retrieval.py
│   ├── prompt.py
│   ├── gemini.py
│   ├── rag.py
│   └── config.py
│
├── data/
│
├── tests/
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/your-username/rag-from-scratch.git

cd rag-from-scratch
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Create Environment File

Create a file named

```text
.env
```

Add your Gemini API Key

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## Build Vector Database

Place your PDF inside

```text
data/raw/
```

Run

```bash
python src/ingest.py
```

---

## Start Chatbot

```bash
python src/app.py
```

---

# 💬 Example

```
Ask: What is Git?

Answer:

Git is the free and open source distributed version control system...
```

---

# 📚 Current Pipeline

✔ PDF Reading

✔ Text Extraction

✔ Chunking

✔ Embedding Generation

✔ ChromaDB Storage

✔ Semantic Retrieval

✔ Prompt Construction

✔ Google Gemini Integration

---

# 🚀 Future Improvements

- Chunk Overlap
- Metadata Storage (Page Number, Source File)
- Multiple PDF Support
- Batch Document Ingestion
- Cross-Encoder Reranking
- Hybrid Search (BM25 + Vector Search)
- Conversation Memory
- FastAPI Backend
- Docker Deployment
- Stream Responses
- Evaluation Metrics

---

# 📖 Learning Outcomes

This project demonstrates practical understanding of:

- Retrieval-Augmented Generation (RAG)
- Vector Embeddings
- Semantic Search
- Vector Databases
- Prompt Engineering
- Google Gemini API
- Clean Modular Architecture
- Python Project Structure

---

# 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

Feel free to fork the repository and submit a pull request.

---

# ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub. 

Change it