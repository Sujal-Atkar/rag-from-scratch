from retrieval import retrieve
from prompt import build_prompt
from gemini import generate

def rag(question):
    context = retrieve(question)

    prompt = build_prompt(question,context)

    answer = generate(prompt)

    return answer