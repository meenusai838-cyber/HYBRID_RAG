from services.hybrid_retriever import hybrid_retrieve
from services.llm import generate_answer


def ask_rag(question: str):
    """
    Complete Hybrid RAG Pipeline
    """

    context = hybrid_retrieve(question)

    answer = generate_answer(
        question=question,
        context=context
    )

    return {
        "answer": answer,
        "sources": context
    }