from fastapi import APIRouter
from pydantic import BaseModel

from services.entity_extractor import extract_entities
from services.graph_builder import create_entity_nodes

router = APIRouter()


class EntityRequest(BaseModel):
    text: str

@router.post("/extract-entities")
def extract(request: EntityRequest):

    entities = extract_entities(request.text)

    create_entity_nodes(entities)

    return {
        "entities": entities,
        "saved": True
    }