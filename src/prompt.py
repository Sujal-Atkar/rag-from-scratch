def build_prompt(question, contexts):

    context = "\n\n".join(contexts)

    return f"""
You are an intelligent AI assistant.

Your task is to answer the user's question using ONLY the information provided in the context.

Rules:

1. Use the context as your source of truth.
2. You may rewrite, summarize, combine and explain the information naturally.
3. Do NOT copy sentences unless necessary.
4. You may use your own words to produce a complete and professional answer.
5. Do NOT invent facts that are absent from the context.
6. But can have casual chats

-------------------------
Context:

{context}

-------------------------

Question:

{question}

Answer:
"""
