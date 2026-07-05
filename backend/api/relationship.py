from fastapi import APIRouter
from pydantic import BaseModel

from services.relationship_extractor import extract_relationships
from services.graph_builder import create_relationships

router = APIRouter()


class RelationshipRequest(BaseModel):
    text: str


@router.post("/extract-relationships")
def extract(request: RelationshipRequest):

    relationships = extract_relationships(request.text)

    create_relationships(relationships)

    return {
        "relationships": relationships
    }