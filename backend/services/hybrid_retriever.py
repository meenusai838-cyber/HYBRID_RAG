from services.retriever import retrieve_documents
from services.graph_store import GraphStore

graph = GraphStore()


def graph_search(question: str):
    """
    Search Neo4j Knowledge Graph.
    """

    with graph.driver.session() as session:

        query = """
        MATCH (n)-[r]->(m)
        WHERE toLower(n.name) CONTAINS toLower($question)
           OR toLower(m.name) CONTAINS toLower($question)

        RETURN
            n.name AS source,
            type(r) AS relationship,
            m.name AS target
        LIMIT 10
        """

        result = session.run(query, question=question)

        return [
            f"{row['source']} -[{row['relationship']}]-> {row['target']}"
            for row in result
        ]


def hybrid_retrieve(question: str):
    """
    Hybrid Retrieval
    """

    vector_docs = retrieve_documents(question)

    graph_docs = graph_search(question)

    context = []

    # Vector Results
    for doc in vector_docs:
        context.append(doc.page_content)

    # Graph Results
    context.extend(graph_docs)

    return "\n".join(context)