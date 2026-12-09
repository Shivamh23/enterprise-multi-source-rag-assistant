# Enterprise Multi-Source RAG Assistant

An AI-powered Retrieval-Augmented Generation (RAG) application that allows users to retrieve information and generate context-aware answers from multiple knowledge sources through a unified interface.

## Overview

The Enterprise Multi-Source RAG Assistant integrates information from different sources into a single retrieval pipeline. It uses LangChain for document processing, Hugging Face for embeddings, ChromaDB for vector storage, and Groq LLMs for response generation.

Users can ask questions through a Streamlit interface and receive answers grounded in retrieved document context.

## Key Features

- **Multi-Source Document Ingestion**
  - Research papers from Arxiv
  - Wikipedia articles
  - Website URLs
  - PDF documents

- **Document Processing**
  - Text extraction
  - Recursive character-based text splitting
  - Configurable chunk size and overlap

- **Vector Embeddings**
  - Hugging Face Sentence Transformers

- **Vector Database**
  - ChromaDB for storing and retrieving document embeddings

- **Retrieval-Augmented Generation**
  - Semantic similarity-based retrieval
  - Context-aware answer generation
  - Source-aware responses

- **Interactive Interface**
  - Streamlit-based user interface
  - Question-answering workflow
  - Retrieved source references

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| LLM Framework | LangChain |
| LLM Provider | Groq |
| Embedding Model | Hugging Face Sentence Transformers |
| Vector Database | ChromaDB |
| Frontend | Streamlit |
| Document Sources | Arxiv, Wikipedia, Web, PDF |
| Dependency Management | uv |

## Project Structure

```text
enterprise-multi-source-rag-assistant/
│
├── Chatbot/                  # Previous chatbot implementation
│
├── main.py                   # Multi-source RAG application
├── Basics.ipynb              # Learning and experimentation notebook
├── pyproject.toml             # Project dependencies
├── uv.lock                    # Locked dependency versions
├── requirements.txt           # Python requirements
├── .python-version            # Python version
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Shivamh23/enterprise-multi-source-rag-assistant.git
cd enterprise-multi-source-rag-assistant
```

### 2. Install uv

```bash
pip install uv
```

### 3. Install Dependencies

```bash
uv sync
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit your API keys or `.env` file.

### 5. Run the Application

```bash
uv run streamlit run main.py
```

## RAG Pipeline Architecture

```text
Arxiv ────────┐
Wikipedia ────┤
Website ──────┼──> Document Loading
PDF ──────────┘
                     |
                     v
              Text Splitting
                     |
                     v
             Hugging Face Embeddings
                     |
                     v
                ChromaDB
                     |
                     v
              Similarity Retrieval
                     |
                     v
              Retrieved Context
                     |
                     v
                 Groq LLM
                     |
                     v
             Contextual Answer
                     |
                     v
               Streamlit UI
```

## Future Improvements

- Hybrid search and metadata filtering
- RAG evaluation using retrieval and answer-quality metrics
- Improved document parsing for tables and scanned PDFs
- Reranking and retrieval optimization
- Conversational memory
- Deployment and monitoring

## Author

**Shivam Saini**

GitHub: [@Shivamh23](https://github.com/Shivamh23)

---

*Built to explore practical applications of Retrieval-Augmented Generation and multi-source knowledge retrieval.*
