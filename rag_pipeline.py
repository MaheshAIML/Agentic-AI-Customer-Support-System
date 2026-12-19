# rag_pipeline.py
from pathlib import Path
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

def create_vectorstore():
    pdf_files = list(Path("knowledge_base").glob("*.pdf"))
    if not pdf_files:
        raise FileNotFoundError(
            "No PDF files found in the 'knowledge_base/' folder. "
            "Add refund_policy.pdf, delivery_policy.pdf, and product_faq.pdf first."
        )

    documents = []
    for pdf in pdf_files:
        loader = PyPDFLoader(str(pdf))
        documents.extend(loader.load())

    if not documents:
        raise ValueError("The PDFs in 'knowledge_base/' appear to be empty.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vectorstore = FAISS.from_documents(chunks, embeddings)
    return vectorstore

vectorstore = create_vectorstore()

def search_knowledge_base(query: str) -> str:
    docs = vectorstore.similarity_search(query, k=3)
    if not docs:
        return "No relevant policy information found."

    return "\n\n".join([
        f"Source: {Path(doc.metadata.get('source', 'Unknown')).name} (Page {doc.metadata.get('page', 0) + 1})\n{doc.page_content}"
        for doc in docs
    ])

def search_knowledge_base(question: str) -> str:
    return "No policy found yet."
