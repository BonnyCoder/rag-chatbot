from embedder import get_embedding
from retriever import retrieve_chunks
from generator import generate_answer

print("🤖 RAG Chatbot Started (type 'exit' to stop)\n")

while True:
    question = input("Ask anything about Sensa: ")

    if question.lower() == "exit":
        print("Bot: Goodbye 👋")
        break


    question_embedding = get_embedding(question)


    chunks = retrieve_chunks(question_embedding)


    answer = generate_answer(question, chunks)


    print("\nBot:", answer)
    print()

