def build_prompt(question, contexts):

    context = "\n\n".join(contexts)

    prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the provided context.

If the answer is not present in the context, simply reply:

"I don't know based on the provided document."

-----------------------
Context:
{context}

-----------------------

Question:
{question}

Answer:
"""

    return prompt