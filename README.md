# Enterprise Multi-Source RAG Assistant

An enterprise-oriented Retrieval-Augmented Generation (RAG) assistant that enables users to retrieve and query information from multiple knowledge sources, including PDF documents, web content, and research resources.

## Overview

This project implements a multi-source RAG pipeline that combines document ingestion, text chunking, semantic embeddings, vector search, retrieval, and large language models to generate context-aware responses.

The system is designed to provide grounded answers based on retrieved knowledge while maintaining source attribution for improved transparency and reliability.

## Key Features

- Multi-source knowledge retrieval
- PDF document processing
- Web content ingestion
- Research content retrieval
- Semantic text embeddings
- Vector database-based retrieval
- Retrieval-Augmented Generation
- Source attribution
- Configurable retrieval parameters
- LLM-powered question answering
- Streamlit-based interface
- FastAPI-based backend/API components

## Architecture

```text
                 ┌─────────────────────┐
                 │    User Question    │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │   Query Processing  │
                 └──────────┬──────────┘
                            │
                            ▼
        ┌──────────────────────────────────────┐
        │         Multi-Source Retrieval      │
        │                                      │
        │   PDFs   │   Web   │   Research    │
        └──────────────────┬───────────────────┘
                           │
                           ▼
                 ┌─────────────────────┐
                 │   Text Chunking     │
                 │   + Embeddings      │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │    Vector Store     │
                 │  ChromaDB / FAISS   │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │     Retriever       │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │        LLM          │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │ Answer + Sources    │
                 └─────────────────────┘
```

## RAG Pipeline

The system follows the following workflow:

1. Load documents from supported knowledge sources.
2. Extract and preprocess the available content.
3. Split documents into smaller chunks using a recursive text splitter.
4. Generate semantic embeddings for the chunks.
5. Store embeddings in vector databases.
6. Retrieve the most relevant chunks for a user query.
7. Pass the retrieved context to the language model.
8. Generate a grounded response.
9. Return the answer along with relevant source information.

## Technology Stack

### Programming
- Python

### Generative AI / RAG
- LangChain
- Large Language Models
- Retrieval-Augmented Generation
- Prompt engineering

### Embeddings
- Hugging Face
- Sentence Transformers
- `sentence-transformers/all-MiniLM-L6-v2`

### Vector Search
- ChromaDB
- FAISS

### Application
- FastAPI
- Streamlit

### Data Processing
- PyMuPDF
- Web loaders
- Document loaders

## Project Structure

```text
enterprise-multi-source-rag-assistant/
│
├── Chatbot/
│   └── APIs/
│       ├── client.py
│       ├── fapp.py
│       └── app.py
│
├── notebooks/
│   ├── RagPipeline.ipynb
│   └── multidpfrags.ipynb
│
├── main.py
├── pyproject.toml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Configuration

Create a `.env` file in the project root and add the required API credentials.

Example:

```env
GROQ_API_KEY=your_api_key_here
```

API keys should never be committed to the repository.

A `.env.example` file is provided as a template for configuring the application.

## Installation

Clone the repository:

```bash
git clone https://github.com/Shivamh23/enterprise-multi-source-rag-assistant.git
cd enterprise-multi-source-rag-assistant
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

After configuring the required environment variables, run the appropriate application entry point.

For the Streamlit interface:

```bash
streamlit run main.py
```

For API-based components, use the relevant FastAPI application provided in the `Chatbot/APIs` directory.

## Example Use Cases

The assistant can be used for:

- Question answering over technical PDF documents
- Searching information across multiple knowledge sources
- Research-oriented question answering
- Enterprise knowledge-base assistants
- Grounded LLM applications

## Challenges Addressed

### 1. Handling Multiple Knowledge Sources

Different sources can have different document structures and content formats. The pipeline standardizes the extracted content before indexing it.

### 2. Retrieval Quality

Retrieval quality depends heavily on chunk size, embedding models, and retriever configuration. These parameters were tuned to improve the relevance of retrieved context.

### 3. Context Grounding

The RAG architecture provides retrieved context to the LLM instead of relying solely on the model's pretrained knowledge.

### 4. Source Attribution

Retrieved sources are retained so that generated responses can be associated with the underlying knowledge used during generation.

## Future Improvements

- Hybrid keyword + semantic retrieval
- Reranking of retrieved documents
- RAG evaluation using retrieval and generation metrics
- OCR support for scanned documents
- Conversation memory
- Production deployment
- Authentication and access control
- Monitoring and observability

## Disclaimer

This project is intended for educational, portfolio, and experimentation purposes. API credentials and private documents should not be committed to the repository.