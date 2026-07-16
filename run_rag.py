import sys
from app.rag import RAG

# Reconfigure stdout to support UTF-8 characters on Windows consoles
sys.stdout.reconfigure(encoding='utf-8')

rag = RAG()

question = input("Ask a question: ")

answer = rag.ask(question)

print("\nAnswer\n")

print(answer)