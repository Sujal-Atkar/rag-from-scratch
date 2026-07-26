from rag import rag


print("=" * 50)
print("RAG Chatbot")
print("=" * 50)

while True:

    question = input("\nAsk: ")

    if question.lower().strip() == "exit":
        break

    answer = rag(question)

    print("\nAnswer:\n")
    print(answer)