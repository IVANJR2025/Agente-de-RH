"""
Agente de RH - Interface Streamlit
==================================
Frontend gourmet para interação dos funcionários com o agente de RH.
"""

import html
import streamlit as st
from dotenv import load_dotenv

from config import BASE_DIR, DOCUMENTOS_PDF, PERSIST_DIRECTORY, CHUNK_SIZE, CHUNK_OVERLAP, EMBEDDING_MODEL
from src.documentos import carregar_documentos, gerar_chunks, enriquecer_chunks
from src.vectorstore import criar_vectorstore
from src.rag import responder_pergunta

# Carrega variáveis de ambiente
load_dotenv()

# =========================
# FUNÇÕES COM CACHE
# =========================

@st.cache_data
def _carregar_e_processar():
    """Carrega documentos, gera chunks e enriquece com metadados (cacheado)."""
    docs = carregar_documentos(DOCUMENTOS_PDF, BASE_DIR)
    chunks = gerar_chunks(docs, CHUNK_SIZE, CHUNK_OVERLAP)
    return enriquecer_chunks(chunks)


@st.cache_resource
def _obter_vectorstore():
    """Obtém o vector store (cacheado como recurso)."""
    chunks = _carregar_e_processar()
    return criar_vectorstore(chunks, PERSIST_DIRECTORY, EMBEDDING_MODEL)

# =========================
# CONFIGURAÇÃO DA PÁGINA
# =========================

st.set_page_config(
    page_title="Agente de RH | Políticas Internas",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================
# ESTILOS CSS GOURMET
# =========================

st.markdown("""
<style>
    /* Importação de fontes */
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700&family=JetBrains+Mono:wght@400;500&display=swap');
    
    /* Variáveis de tema */
    :root {
        --primary: #0f766e;
        --primary-light: #14b8a6;
        --primary-dark: #0d5c56;
        --accent: #f59e0b;
        --bg-dark: #0f172a;
        --bg-card: #1e293b;
        --bg-input: #334155;
        --text-primary: #f8fafc;
        --text-secondary: #94a3b8;
        --border: #475569;
        --success: #22c55e;
        --radius: 12px;
        --shadow: 0 4px 24px rgba(0,0,0,0.2);
    }
    
    /* Override Streamlit */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #0f766e 100%);
        background-attachment: fixed;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e293b 0%, #0f172a 100%);
        border-right: 1px solid rgba(71, 85, 105, 0.5);
    }
    
    [data-testid="stSidebar"] .stMarkdown {
        color: var(--text-primary);
    }
    
    /* Hero Section */
    .hero-section {
        background: linear-gradient(135deg, rgba(15, 118, 110, 0.2) 0%, rgba(30, 41, 59, 0.8) 100%);
        border: 1px solid rgba(20, 184, 166, 0.2);
        border-radius: var(--radius);
        padding: 2.5rem;
        margin-bottom: 2rem;
        box-shadow: var(--shadow);
        backdrop-filter: blur(10px);
    }
    
    .hero-title {
        font-family: 'DM Sans', sans-serif;
        font-size: 2.2rem;
        font-weight: 700;
        color: var(--text-primary);
        margin-bottom: 0.5rem;
        letter-spacing: -0.02em;
    }
    
    .hero-subtitle {
        font-family: 'DM Sans', sans-serif;
        font-size: 1rem;
        color: var(--text-secondary);
        line-height: 1.6;
    }
    
    /* Cards de resposta */
    .response-card {
        background: linear-gradient(145deg, rgba(30, 41, 59, 0.95) 0%, rgba(15, 23, 42, 0.98) 100%);
        border: 1px solid rgba(71, 85, 105, 0.6);
        border-radius: var(--radius);
        padding: 1.5rem 2rem;
        margin: 1rem 0;
        box-shadow: var(--shadow);
        border-left: 4px solid var(--primary-light);
    }
    
    .source-card {
        background: rgba(30, 41, 59, 0.7);
        border: 1px solid rgba(71, 85, 105, 0.4);
        border-radius: 10px;
        padding: 1.25rem;
        margin: 0.75rem 0;
        transition: all 0.2s ease;
    }
    
    .source-card:hover {
        border-color: rgba(20, 184, 166, 0.4);
        box-shadow: 0 2px 12px rgba(15, 118, 110, 0.15);
    }
    
    .badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        font-family: 'JetBrains Mono', monospace;
    }
    
    .badge-ferias { background: rgba(34, 197, 94, 0.2); color: #4ade80; }
    .badge-home_office { background: rgba(59, 130, 246, 0.2); color: #60a5fa; }
    .badge-conduta { background: rgba(245, 158, 11, 0.2); color: #fbbf24; }
    .badge-geral { background: rgba(148, 163, 184, 0.2); color: #94a3b8; }
    
    /* Botões de exemplo */
    .example-btn {
        background: linear-gradient(135deg, rgba(15, 118, 110, 0.3) 0%, rgba(20, 184, 166, 0.2) 100%);
        border: 1px solid rgba(20, 184, 166, 0.4);
        border-radius: 8px;
        padding: 0.75rem 1.25rem;
        margin: 0.25rem;
        color: var(--text-primary);
        font-size: 0.9rem;
        cursor: pointer;
        transition: all 0.2s ease;
    }
    
    .example-btn:hover {
        background: rgba(20, 184, 166, 0.3);
        border-color: var(--primary-light);
        transform: translateY(-1px);
    }
    
    /* Input estilizado */
    div[data-testid="stTextInput"] input {
        background: rgba(30, 41, 59, 0.8) !important;
        border: 1px solid rgba(71, 85, 105, 0.6) !important;
        border-radius: 10px !important;
        color: var(--text-primary) !important;
    }
    
    div[data-testid="stTextInput"] input:focus {
        border-color: var(--primary-light) !important;
        box-shadow: 0 0 0 2px rgba(20, 184, 166, 0.2) !important;
    }
    
    /* Esconder elementos do Streamlit */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Animação suave */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .fade-in {
        animation: fadeIn 0.4s ease-out;
    }
</style>
""", unsafe_allow_html=True)

# =========================
# SIDEBAR
# =========================

with st.sidebar:
    st.markdown("### 🏢 Navegação")
    st.markdown("---")
    
    st.markdown("**Documentos carregados:**")
    for doc in DOCUMENTOS_PDF:
        st.markdown(f"• `{doc}`")
    
    st.markdown("---")
    st.markdown("**Sobre o Agente**")
    st.markdown("""
    Este agente utiliza:
    - **RAG** para recuperação de contexto
    - **LangChain** para orquestração
    - **Chunks + Metadados** para buscas precisas
    - **Reranking** para relevância
    """)
    
    st.markdown("---")
    st.caption("Desenvolvido para empresas • v1.0")

# =========================
# CONTEÚDO PRINCIPAL
# =========================

# Hero Section
st.markdown("""
<div class="hero-section">
    <div class="hero-title">🤖 Agente de RH — Políticas Internas</div>
    <div class="hero-subtitle">
        Consulte políticas de férias, home office e código de conduta de forma inteligente. 
        O agente utiliza IA para encontrar as informações mais relevantes nos documentos da empresa.
    </div>
</div>
""", unsafe_allow_html=True)

# Perguntas de exemplo
st.markdown("**Perguntas sugeridas:**")
col1, col2, col3 = st.columns(3)

with col1:
    if st.button(
        "📅 Regras de férias",
        key="ex1",
        use_container_width=True,
        type="secondary"
    ):
        st.session_state.pergunta_input = "Quais são as regras para concessão de férias aos colaboradores?"
        st.rerun()

with col2:
    if st.button(
        "🏠 Home office",
        key="ex2",
        use_container_width=True,
        type="secondary"
    ):
        st.session_state.pergunta_input = "Quem pode trabalhar em regime de home office e quais são as condições?"
        st.rerun()

with col3:
    if st.button(
        "📋 Código de conduta",
        key="ex3",
        use_container_width=True,
        type="secondary"
    ):
        st.session_state.pergunta_input = "Quais comportamentos são considerados inadequados segundo o código de conduta da empresa?"
        st.rerun()

# Input principal
pergunta = st.text_input(
    "Digite sua pergunta sobre políticas internas de RH:",
    placeholder="Ex: Quantos dias de férias tenho direito por ano?",
    key="pergunta_input",
    label_visibility="collapsed"
)

# Processar pergunta
if pergunta.strip():
    with st.spinner("🔍 Consultando políticas internas e preparando resposta..."):
        try:
            vectorstore = _obter_vectorstore()
            resposta, fontes = responder_pergunta(pergunta, vectorstore)
            
            # Resposta (escape HTML para segurança)
            resposta_safe = html.escape(resposta).replace('\n', '<br>')
            st.markdown("### 📝 Resposta")
            st.markdown(f"""
            <div class="response-card fade-in">
                {resposta_safe}
            </div>
            """, unsafe_allow_html=True)
            
            # Fontes
            st.markdown("### 📚 Fontes utilizadas")
            for i, doc in enumerate(fontes, start=1):
                categoria = doc.metadata.get("categoria", "geral")
                badge_class = f"badge-{categoria}"
                st.markdown(f"""
                <div class="source-card fade-in">
                    <div style="display: flex; align-items: center; gap: 0.5rem; margin-bottom: 0.75rem;">
                        <span class="badge {badge_class}">Trecho {i}</span>
                        <span style="color: var(--text-secondary); font-size: 0.85rem;">{doc.metadata.get('documento', 'N/A')}</span>
                    </div>
                    <p style="color: var(--text-primary); font-size: 0.95rem; line-height: 1.6; margin: 0;">{html.escape(doc.page_content[:300])}...</p>
                </div>
                """, unsafe_allow_html=True)
                
                with st.expander(f"Ver trecho completo {i}"):
                    st.write(f"**Documento:** {doc.metadata.get('documento')}")
                    st.write(f"**Categoria:** {categoria}")
                    st.write(doc.page_content)
                    
        except FileNotFoundError as e:
            st.error("""
            **Documentos não encontrados.** Execute o script para gerar os PDFs de exemplo:
            ```
            python scripts/gerar_documentos_exemplo.py
            ```
            """)
        except Exception as e:
            st.error(f"Erro ao processar: {str(e)}")
            st.info("Verifique se a variável OPENAI_API_KEY está configurada no arquivo .env")

else:
    # Estado vazio - mensagem de boas-vindas
    st.markdown("""
    <div style="text-align: center; padding: 3rem; color: var(--text-secondary);">
        <p style="font-size: 1.1rem;">👆 Digite sua pergunta acima ou clique em uma das sugestões para começar.</p>
    </div>
    """, unsafe_allow_html=True)
