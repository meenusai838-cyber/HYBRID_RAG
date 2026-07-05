import os

from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()


class GraphStore:

    def __init__(self):

        self.driver = GraphDatabase.driver(
            os.getenv("NEO4J_URI"),
            auth=(
                os.getenv("NEO4J_USERNAME"),
                os.getenv("NEO4J_PASSWORD")
            )
        )

    def close(self):
        self.driver.close()

    def test_connection(self):

        with self.driver.session() as session:

            result = session.run("RETURN 'Neo4j Connected!' AS message")

            return result.single()["message"]