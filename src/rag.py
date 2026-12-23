from retrieval import retrieve
from context_builder import build_context
from prompt import build_prompt
from gemini import generate

def rag(question):
    retrieved_chunks = retrieve(question)

    context = build_context(retrieved_chunks)

    prompt = build_prompt(question, context)

    answer = generate(prompt)

    return answer