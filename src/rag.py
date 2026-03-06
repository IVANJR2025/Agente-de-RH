"""
Pipeline RAG completo: recuperação, reranking e geração.
"""

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document


def rerank_documentos(pergunta: str, documentos: list[Document], llm: ChatOpenAI) -> list[Document]:
    """
    Reordena os documentos recuperados com base na relevância usando o LLM.
    """
    prompt_rerank = PromptTemplate(
        input_variables=["pergunta", "texto"],
        template="""
Você é um especialista em políticas internas de RH.

Pergunta do usuário:
{pergunta}

Trecho do documento:
{texto}

Avalie a relevância desse trecho para responder a pergunta.
Responda apenas com um número de 0 a 10.
"""
    )

    documentos_com_score = []

    for doc in documentos:
        score_str = llm.invoke(
            prompt_rerank.format(pergunta=pergunta, texto=doc.page_content)
        ).content

        try:
            score = float(score_str.strip())
        except (ValueError, AttributeError):
            score = 0.0

        documentos_com_score.append((score, doc))

    documentos_ordenados = sorted(documentos_com_score, key=lambda x: x[0], reverse=True)
    return [doc for _, doc in documentos_ordenados]


def responder_pergunta(
    pergunta: str,
    vectorstore: Chroma,
    llm_model: str = "gpt-4o-mini",
    k_retrieval: int = 8,
    k_final: int = 4
) -> tuple[str, list[Document]]:
    """
    Pipeline completo: recuperação → reranking → geração de resposta.
    """
    llm = ChatOpenAI(model=llm_model, temperature=0)

    documentos_recuperados = vectorstore.similarity_search(pergunta, k=k_retrieval)
    documentos_rerankeados = rerank_documentos(pergunta, documentos_recuperados, llm)
    contexto_final = documentos_rerankeados[:k_final]

    contexto_texto = "\n\n".join(doc.page_content for doc in contexto_final)

    prompt_final = f"""
Você é um agente de RH corporativo.
Responda APENAS com base nas políticas internas abaixo.
Se a informação não estiver no contexto, indique que não encontrou a informação nas políticas disponíveis.

Contexto:
{contexto_texto}

Pergunta:
{pergunta}
"""

    resposta = llm.invoke(prompt_final)
    return resposta.content, contexto_final
