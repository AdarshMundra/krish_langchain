# LangChain Tutorial Project Overview

## Project Structure

This project contains 10 different modules demonstrating various LangChain capabilities and integrations.

### Directory Structure

```
langchain-krish-naik/
├── 01_Chatbot/          # Basic OpenAI chatbot with Streamlit
├── 02_API/              # FastAPI server with LangServe
├── 03_RAG/              # Retrieval Augmented Generation
├── 04_Chain/            # LangChain chains implementation
├── 05_Agents/           # Multi-tool agents (Wikipedia, Arxiv, Custom)
├── 06_groq/             # Groq API integration
├── 07_hugging_face/     # Hugging Face models integration
├── 08_llama3/           # Llama3 model implementation
├── 09_objectBox/        # ObjectBox vector database
├── 10_opeanai4o/        # OpenAI GPT-4o implementation
├── .env                 # Environment variables
└── requirements.txt     # Project dependencies
```

## Module Descriptions

### 01_Chatbot
- **Purpose**: Basic chatbot using OpenAI GPT-3.5-turbo
- **Framework**: Streamlit web interface
- **Features**: Simple Q&A with LangSmith tracking
- **Files**: `app.py`, `localllm.py`

### 02_API
- **Purpose**: REST API server for LangChain models
- **Framework**: FastAPI with LangServe
- **Endpoints**: `/openai`, `/joke`
- **Features**: OpenAI model serving, joke generation
- **Files**: `app.py`, `client.py`

### 03_RAG
- **Purpose**: Retrieval Augmented Generation implementation
- **Documents**: PDF files (`../sample_data/attention.pdf`), text files (`speech.txt`)
- **Features**: Document processing and retrieval
- **Files**: `simplerag.ipynb`

### 04_Chain
- **Purpose**: LangChain chains and retrievers
- **Documents**: PDF processing (`../sample_data/attention.pdf`)
- **Features**: Chain composition, document retrieval
- **Files**: `app.py`, `retriever.ipynb`

### 05_Agents
- **Purpose**: Multi-tool agent system
- **Tools**: Wikipedia, Arxiv, Custom URL retriever
- **Features**: 
  - Wikipedia search integration
  - Arxiv research paper search
  - Custom web content retrieval
  - Interactive CLI interface
- **Files**: `agents.ipynb`, `app.py`

### 06_groq
- **Purpose**: Groq API integration
- **Models**: Llama3 via Groq
- **Features**: Fast inference with Groq
- **Files**: `app.py`, `app1.py`, `groq.ipynb`, `llama3.py`

### 07_hugging_face
- **Purpose**: Hugging Face models integration
- **Documents**: US Census data (4 PDF files)
- **Features**: Local model deployment, document processing
- **Files**: `app.py`, `huggingface.ipynb`

### 08_llama3
- **Purpose**: Llama3 model implementation
- **Documents**: US Census data (4 PDF files)
- **Features**: Local Llama3 deployment
- **Files**: `app.py`, `llama3.py`

### 09_objectBox
- **Purpose**: ObjectBox vector database integration
- **Database**: Local ObjectBox instance (`data.mdb`, `lock.mdb`)
- **Documents**: US Census data (4 PDF files)
- **Features**: Vector storage and retrieval
- **Files**: `app.py`, `new_app.py`

### 10_opeanai4o
- **Purpose**: OpenAI GPT-4o implementation
- **Database**: ObjectBox integration
- **Features**: Advanced GPT-4o capabilities with RAG
- **Files**: `app.py`, `GPT4o_Lanchain_RAG.ipynb`

## Configuration

### Environment Variables (.env)
- `OPENAI_API_KEY`: OpenAI API access
- `LANGCHAIN_API_KEY`: LangSmith tracking
- `LANGCHAIN_PROJECT`: Project name for tracking
- `GROQ_API_KEY`: Groq API access
- `Hugging_face_API`: Hugging Face API access

### Dependencies (requirements.txt)
- **Core**: `langchain_openai`, `langchain-ollama`, `langchain_core`
- **Web**: `streamlit`, `fastapi`, `uvicorn`
- **Vector DBs**: `chromadb`, `faiss-cpu`
- **Document Processing**: `pypdf`, `bs4`
- **APIs**: `arxiv`, `wikipedia`
- **Utilities**: `python-dotenv`, `sse_starlette`

## Key Features Implemented

1. **Multiple LLM Integrations**: OpenAI, Groq, Hugging Face, Llama3
2. **Vector Databases**: FAISS, ChromaDB, ObjectBox
3. **Document Processing**: PDF parsing, text splitting
4. **Web Interfaces**: Streamlit apps, FastAPI servers
5. **Agent Systems**: Multi-tool agents with Wikipedia/Arxiv
6. **RAG Implementation**: Document retrieval and generation
7. **API Serving**: LangServe integration for model deployment

## Usage Patterns

- **Development**: Jupyter notebooks for experimentation
- **Production**: Streamlit/FastAPI apps for deployment
- **Research**: Integration with academic sources (Arxiv, Wikipedia)
- **Document Analysis**: PDF processing with US Census data

## Technical Architecture

- **Chain Pattern**: Prompt → LLM → Output Parser
- **RAG Pattern**: Document Loader → Text Splitter → Vector Store → Retriever
- **Agent Pattern**: Tools → Agent → Executor
- **API Pattern**: FastAPI → LangServe → Model Endpoints