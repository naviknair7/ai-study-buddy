from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document

EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
embedding_model = HuggingFaceEmbeddings(model_name=EMBED_MODEL)

def create_vector_store(text: str, source_name: str = "PDF"):
    """
    Split text into chunks, attach source metadata, and create FAISS vector store.
    """
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_text(text)

    documents = [
        Document(page_content=chunk, metadata={"source": f"{source_name}_chunk_{i}"})
        for i, chunk in enumerate(chunks)
    ]

    vector_store = FAISS.from_documents(documents, embedding_model)
    return vector_store

def query_vector_store(vector_store, query: str, top_k: int = 3):
    """
    Retrieve top-k relevant chunks from the FAISS vector store with source info.
    """
    docs = vector_store.similarity_search(query, k=top_k)
    return [
        {"content": doc.page_content, "source": doc.metadata.get("source", "Unknown")}
        for doc in docs
    ]
