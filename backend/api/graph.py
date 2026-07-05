from fastapi import APIRouter

from services.graph_store import GraphStore

router = APIRouter()

graph = GraphStore()


@router.get("/graph/test")
def test_graph():

    message = graph.test_connection()

    return {
        "status": message
    }