"""
Módulo do vector store (Chroma).
"""

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document


def criar_vectorstore(
    chunks: list[Document],
    persist_directory: str,
    embedding_model: str = "text-embedding-3-small"
) -> Chroma:
    """
    Cria o banco vetorial a partir dos chunks.
    """
    embeddings = OpenAIEmbeddings(model=embedding_model)
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=persist_directory
    )
    return vectorstore
