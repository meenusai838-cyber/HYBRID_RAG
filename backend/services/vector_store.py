from langchain_chroma import Chroma
from langchain_core.documents import Document

from services.embedding import embeddings

CHROMA_DB_DIR = "./chroma_db"

vector_store = Chroma(
    persist_directory=CHROMA_DB_DIR,
    embedding_function=embeddings,
)


def store_chunks(chunks):

    docs = []

    for chunk in chunks:

        docs.append(
            Document(
                page_content=chunk["text"],
                metadata=chunk["metadata"]
            )
        )

    vectorstore = Chroma(
        persist_directory=CHROMA_DB_DIR,
        embedding_function=embeddings
    )

    vectorstore.add_documents(docs)

    return len(docs)

def search_documents(question: str):

    results = vector_store.similarity_search(
        question,
        k=5
    )

    return [doc.page_content for doc in results]