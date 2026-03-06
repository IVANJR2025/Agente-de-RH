# 🤖 Agente de RH — Políticas Internas

Agente inteligente de Recursos Humanos que utiliza **RAG** (Retrieval-Augmented Generation), **LangChain** para orquestração, **chunks com metadados** e **reranking** para responder perguntas sobre políticas internas da empresa. Interface moderna em **Streamlit** para interação dos funcionários.

---

## 📋 Índice

- [Visão Geral](#-visão-geral)
- [Arquitetura](#-arquitetura)
- [Requisitos](#-requisitos)
- [Instalação](#-instalação)
- [Configuração](#-configuração)
- [Uso](#-uso)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Tecnologias](#-tecnologias)
- [Personalização](#-personalização)
- [Troubleshooting](#-troubleshooting)

---

## 🎯 Visão Geral

O Agente de RH permite que colaboradores consultem políticas internas (férias, home office, código de conduta) de forma natural, em linguagem natural. O sistema:

1. **Carrega** documentos PDF de políticas
2. **Divide** em chunks semânticos com overlap
3. **Enriquece** com metadados (categoria: férias, home_office, conduta)
4. **Indexa** no banco vetorial Chroma
5. **Recupera** os trechos mais similares à pergunta
6. **Reranka** com LLM para maior precisão
7. **Gera** a resposta final com base no contexto

---

## 🏗 Arquitetura

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   Documentos    │────▶│  Chunking +       │────▶│  Chroma         │
│   PDF          │     │  Metadados        │     │  Vector Store   │
└─────────────────┘     └──────────────────┘     └────────┬────────┘
                                                          │
┌─────────────────┐     ┌──────────────────┐              │
│   Resposta      │◀────│  LLM (GPT-4o)     │◀─────────────┤
│   ao Usuário    │     │  + Reranking      │              │
└─────────────────┘     └──────────────────┘              │
                                                          │
                        ┌──────────────────┐              │
                        │  Similarity      │◀─────────────┘
                        │  Search (k=8)    │
                        └──────────────────┘
```

### Pipeline RAG

| Etapa | Descrição |
|-------|-----------|
| **1. Carregamento** | PDFs carregados via PyPDFLoader |
| **2. Chunking** | RecursiveCharacterTextSplitter (800 chars, overlap 150) |
| **3. Metadados** | Categorização: `ferias`, `home_office`, `conduta`, `geral` |
| **4. Embeddings** | OpenAI `text-embedding-3-small` |
| **5. Retrieval** | Similarity search (top 8) |
| **6. Reranking** | LLM avalia relevância (0–10) e reordena |
| **7. Geração** | Top 4 chunks → prompt → resposta final |

---

## 📦 Requisitos

- **Python** 3.10+
- **OpenAI API Key** (para embeddings e LLM)
- Conexão com internet

---

## 🚀 Instalação

### 1. Clone ou acesse o diretório do projeto

```bash
cd "Agente de RH"
```

### 2. Crie um ambiente virtual (recomendado)

```bash
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate   # Linux/macOS
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Gere os documentos PDF de exemplo

```bash
python scripts/gerar_documentos_exemplo.py
```

Isso cria a pasta `documentos/` com:
- `politica_ferias.pdf`
- `politica_home_office.pdf`
- `codigo_conduta.pdf`

---

## ⚙️ Configuração

### Variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
OPENAI_API_KEY=sk-proj-sua-chave-aqui
```

Ou copie o exemplo:

```bash
copy .env.example .env   # Windows
# cp .env.example .env   # Linux/macOS
```

Edite o `.env` e insira sua chave da OpenAI.

> ⚠️ **Segurança:** Nunca commite o arquivo `.env` ou exponha sua API key.

---

## 🖥 Uso

### Iniciar a aplicação

```bash
streamlit run app.py
```

O navegador abrirá em `http://localhost:8501`.

### Fluxo de uso

1. **Digite uma pergunta** no campo de texto ou clique em uma sugestão
2. O agente consulta as políticas e retorna a resposta
3. As **fontes** utilizadas são exibidas com documento e categoria

### Exemplos de perguntas

- *Quais são as regras para concessão de férias aos colaboradores?*
- *Quem pode trabalhar em regime de home office e quais são as condições?*
- *Quais comportamentos são considerados inadequados segundo o código de conduta da empresa?*
- *Quantos dias de férias tenho direito por ano?*
- *Posso converter parte das férias em abono pecuniário?*

---

## 📁 Estrutura do Projeto

```
Agente de RH/
├── app.py                    # Aplicação Streamlit (entrada)
├── config.py                 # Configurações centralizadas
├── requirements.txt          # Dependências Python
├── .env.example              # Exemplo de variáveis de ambiente
├── README.md                 # Este arquivo
│
├── src/
│   ├── documentos.py         # Carregamento, chunking e metadados
│   ├── vectorstore.py        # Chroma vector store
│   └── rag.py                # Pipeline RAG (retrieval, rerank, geração)
│
├── scripts/
│   └── gerar_documentos_exemplo.py   # Gera PDFs de exemplo
│
├── documentos/               # PDFs de políticas (gerados pelo script)
│   ├── politica_ferias.pdf
│   ├── politica_home_office.pdf
│   └── codigo_conduta.pdf
│
└── chroma_rh/                # Banco vetorial (criado automaticamente)
```

---

## 🛠 Tecnologias

| Componente | Tecnologia |
|------------|------------|
| Framework Web | Streamlit |
| Orquestração | LangChain |
| Embeddings | OpenAI `text-embedding-3-small` |
| LLM | OpenAI `gpt-4o-mini` |
| Vector Store | ChromaDB |
| Document Loader | PyPDF |
| PDF Generation | ReportLab |

---

## 🔧 Personalização

### Adicionar novos documentos

1. Coloque os PDFs na pasta `documentos/`
2. Atualize `DOCUMENTOS_PDF` em `config.py`:

```python
DOCUMENTOS_PDF = [
    "documentos/politica_ferias.pdf",
    "documentos/politica_home_office.pdf",
    "documentos/codigo_conduta.pdf",
    "documentos/nova_politica.pdf",  # novo
]
```

3. Se necessário, ajuste `enriquecer_chunks()` em `src/documentos.py` para novas categorias.

### Ajustar parâmetros RAG

Em `config.py`:

```python
CHUNK_SIZE = 800        # Tamanho dos chunks
CHUNK_OVERLAP = 150     # Overlap entre chunks
TOP_K_RETRIEVAL = 8     # Documentos recuperados antes do rerank
TOP_K_RERANK = 4        # Documentos usados no contexto final
```

### Trocar modelo de LLM

```python
LLM_MODEL = "gpt-4o"   # Mais capaz, maior custo
# ou
LLM_MODEL = "gpt-4o-mini"  # Padrão, mais econômico
```

---

## 🔍 Troubleshooting

### "Documentos não encontrados"

Execute o script de geração:

```bash
python scripts/gerar_documentos_exemplo.py
```

### "OPENAI_API_KEY não configurada"

Verifique se o arquivo `.env` existe e contém `OPENAI_API_KEY=sk-...`.

### Erro ao carregar Chroma

Exclua a pasta `chroma_rh/` e reinicie a aplicação para recriar o índice.

### Respostas lentas

- O reranking faz várias chamadas ao LLM (uma por chunk). Para acelerar, reduza `TOP_K_RETRIEVAL` em `config.py`.
- O cache do Streamlit evita reprocessar documentos a cada pergunta.

---

## 📄 Licença

Projeto desenvolvido como exemplo para empresas. Uso livre para fins educacionais e internos.

---

**Desenvolvido para empresas • v1.0**
