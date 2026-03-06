"""
Configurações centralizadas do Agente de RH.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Diretórios
BASE_DIR = Path(__file__).resolve().parent
DOCS_DIR = BASE_DIR / "documentos"
PERSIST_DIRECTORY = str(BASE_DIR / "chroma_rh")

# Documentos PDF (relativos a BASE_DIR)
DOCUMENTOS_PDF = [
    "documentos/politica_ferias.pdf",
    "documentos/politica_home_office.pdf",
    "documentos/codigo_conduta.pdf",
]

# Modelos
EMBEDDING_MODEL = "text-embedding-3-small"
LLM_MODEL = "gpt-4o-mini"

# RAG
CHUNK_SIZE = 800
CHUNK_OVERLAP = 150
TOP_K_RETRIEVAL = 8
TOP_K_RERANK = 4

# API Key (deve vir de variável de ambiente)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
