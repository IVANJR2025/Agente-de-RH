"""
Agente de RH - Módulos RAG
"""
from .documentos import carregar_documentos, gerar_chunks, enriquecer_chunks
from .vectorstore import criar_vectorstore
from .rag import responder_pergunta

__all__ = [
    "carregar_documentos",
    "gerar_chunks",
    "enriquecer_chunks",
    "criar_vectorstore",
    "responder_pergunta",
]
