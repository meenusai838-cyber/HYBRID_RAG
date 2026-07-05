from services.hybrid_retriever import hybrid_search
from services.llm import ask_llm


def generate_answer(question: str):
    """
    Hybrid RAG Pipeline
    """

    # Step 1
    context = hybrid_search(question)

    # Step 2
    prompt = f"""
You are an AI assistant.

Use ONLY the context below.

Context:
{context}

Question:
{question}

Answer:
"""

    # Step 3
    answer = ask_llm(prompt)

    return answer, context