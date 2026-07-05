from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.upload import router as upload_router
from api.chat import router as chat_router
from api.graph import router as graph_router
from api.entity import router as entity_router
from api.relationship import router as relationship_router


app = FastAPI(
    title="Hybrid RAG API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload_router)
app.include_router(graph_router)
app.include_router(entity_router)
app.include_router(relationship_router)
app.include_router(chat_router)


@app.get("/")
def home():
    return {
        "message": "Hybrid RAG API Running 🚀"
    }