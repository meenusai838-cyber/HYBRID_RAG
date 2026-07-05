from services.hybrid_retriever import hybrid_retrieve
from services.llm import llm
from services.prompt import prompt


def ask_hybrid(question):

    vector_docs, graph_results = hybrid_retrieve(question)

    vector_context = "\n\n".join(
        doc.page_content
        for doc in vector_docs
    )

    graph_context = "\n".join(
        f"{g['source']} --{g['relationship']}--> {g['target']}"
        for g in graph_results
    )

    context = f"""
VECTOR CONTEXT
--------------
{vector_context}

GRAPH CONTEXT
-------------
{graph_context}
"""

    messages = prompt.format_messages(
        context=context,
        question=question
    )

    response = llm.invoke(messages)

    return {
        "answer": response.content,
        "vector_sources": [
            doc.metadata for doc in vector_docs
        ],
        "graph_results": graph_results
    }