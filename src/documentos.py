"""
Módulo de carregamento e processamento de documentos.
"""

from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


def carregar_documentos(caminhos: list[str], base_dir: Path | None = None) -> list[Document]:
    """
    Carrega os PDFs de políticas internas de RH.
    """
    base = base_dir or Path.cwd()
    documentos = []

    for caminho in caminhos:
        path = base / caminho
        if not path.exists():
            raise FileNotFoundError(f"Documento não encontrado: {path}")

        loader = PyPDFLoader(str(path))
        docs = loader.load()

        for doc in docs:
            doc.metadata["documento"] = caminho

        documentos.extend(docs)

    return documentos


def gerar_chunks(documentos: list[Document], chunk_size: int = 800, chunk_overlap: int = 150) -> list[Document]:
    """
    Divide os documentos em chunks semânticos.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    return splitter.split_documents(documentos)


def enriquecer_chunks(chunks: list[Document]) -> list[Document]:
    """
    Classifica os chunks por categoria semântica com base no conteúdo.
    """
    for chunk in chunks:
        texto = chunk.page_content.lower()

        if "férias" in texto:
            chunk.metadata["categoria"] = "ferias"
        elif "home office" in texto or "remoto" in texto:
            chunk.metadata["categoria"] = "home_office"
        elif "conduta" in texto or "ética" in texto:
            chunk.metadata["categoria"] = "conduta"
        else:
            chunk.metadata["categoria"] = "geral"

    return chunks
