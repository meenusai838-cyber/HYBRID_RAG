from neo4j import GraphDatabase

driver = GraphDatabase.driver(
    "bolt://localhost:7687",
    auth=("neo4j", "password123")
)


def search_graph(question: str):

    query = """
    MATCH (n)
    WHERE toLower(n.name) CONTAINS toLower($question)
    RETURN n.name LIMIT 5
    """

    with driver.session() as session:
        result = session.run(
            query,
            question=question
        )

        return [record["n.name"] for record in result]