from langchain_chroma import Chroma

from services.embedding import embeddings

DB_PATH = "chroma_db"


def retrieve_documents(query: str, k: int = 4):
    """
    Retrieve the most relevant chunks from ChromaDB.
    """

    vectorstore = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embeddings
    )

    results = vectorstore.similarity_search(
        query=query,
        k=k
    )

    return results