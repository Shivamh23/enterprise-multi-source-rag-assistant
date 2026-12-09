import os
from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_community.document_loaders import (
    ArxivLoader,
    WikipediaLoader,
    WebBaseLoader,
    PyPDFLoader
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")

## LLM Integration
model=ChatGroq(model="openai/gpt-oss-20b",temperature=0.3)

## Data Sources
DATA_SOURCES = {
    "arxiv": ["Retrieval Augmented Generation"],
    "wikipedia": ["Artificial Intelligence"],
    "website": ["https://python.langchain.com/docs/introduction/"],
    "pdf": ["D:\multi-Source-rag-Assistant\dl-book orreliy.pdf"]
}

## Documents Ingestion

def load_documents():

    documents = []

    for source_type, sources in DATA_SOURCES.items():
        for source in sources:
            try:
                if source_type == "arxiv":
                    loader = ArxivLoader(query=source, load_max_docs=2)

                elif source_type == "wikipedia":
                    loader = WikipediaLoader(query=source, load_max_docs=2)

                elif source_type == "website":
                    loader = WebBaseLoader(web_paths=(source,))

                else:
                    if not os.path.exists(source):
                        print(f"PDF not found: {source}")
                        continue
                    loader = PyPDFLoader(source)

                docs = loader.load()

                for doc in docs:
                    doc.metadata.update({
                        "source_type": source_type,
                        "source": source
                    })

                documents.extend(docs)
                print(f"{source_type}: Loaded {len(docs)} documents")

            except Exception as e:
                print(f"Error loading {source}: {e}")

    return documents

## Chunking Documents

def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    return splitter.split_documents(documents)


## EMBEDDINGS + VECTOR DB 

def create_vector_store(chunks):

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = Chroma(
        collection_name="multi_source_rag",
        embedding_function=embeddings,
        persist_directory="./chroma_db"
    )

    if chunks:
        vector_store.add_documents(chunks)

    return vector_store


## RAG PIPELINE 

def main():

    documents = load_documents()

    if not documents:
        print("No documents loaded!")
        return

    chunks = split_documents(documents)
    print(f"\nTotal chunks: {len(chunks)}")

    vector_store = create_vector_store(chunks)

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 4}
    )

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0,
        api_key=os.getenv("GROQ_API_KEY")
    )

    print("\nMulti-Source RAG Assistant Ready!")

    while True:

        question = input("\nAsk your question: ").strip()

        if question.lower() in ["exit", "quit"]:
            break

        if not question:
            continue

        docs = retriever.invoke(question)

        context = "\n\n".join(
            f"Source: {doc.metadata.get('source')}\n"
            f"Type: {doc.metadata.get('source_type')}\n"
            f"Content: {doc.page_content}"
            for doc in docs
        )

        prompt = f"""
                You are an Enterprise Multi-Source RAG Assistant.

                Answer the user's question using ONLY the
                information provided in the retrieved context.

                Instructions:
                1. Provide clear and accurate answers.
                2. Do not invent information.
                3. If the context does not contain the answer,
                clearly state that the information is unavailable.
                4. Use relevant information from different sources
                when available.
                5. Maintain a professional response.

                Retrieved Context:
                {context}

                User Question:
                {question}

                """
       
        response = llm.invoke(prompt)

        print("\nAnswer:\n", response.content)

        print("\nSources:")
        for doc in docs:
            print(
                doc.metadata.get("source_type"),
                "-",
                doc.metadata.get("source")
            )


## STREAMLIT UI 

import streamlit as st

st.set_page_config(
    page_title="Multi-Source RAG Assistant",
    page_icon="🤖"
)

st.title("🤖 Multi-Source RAG Assistant")

st.write("Ask questions from Arxiv, Wikipedia, Websites and PDFs.")

st.divider()

question = st.text_input("Enter your question")

if st.button("Submit"):
    st.write("Your question:", question)

st.divider()

st.subheader("Answer")
st.info("Your answer will appear here.")

st.subheader("Sources")
st.write("Retrieved sources will appear here.")

if __name__ == "__main__":
    main()


