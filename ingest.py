"""Ingest documents from /docs into chroma vector store."""
import os
import chromadb
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, StorageContext, Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore

# Use local HuggingFace embeddings — no API key required
Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")

DOCS_PATH = os.environ.get("DOCS_PATH", "./docs")
CHROMA_PATH = os.environ.get("CHROMA_PATH", "./data/chroma")
CHROMA_COLLECTION = "documents"


def ingest():
    documents = SimpleDirectoryReader(DOCS_PATH).load_data()

    chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = chroma_client.get_or_create_collection(CHROMA_COLLECTION)

    vector_store = ChromaVectorStore(chroma_collection=collection)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)

    VectorStoreIndex.from_documents(documents, storage_context=storage_context)

    print(f"Ingested {len(documents)} documents from {DOCS_PATH}")


if __name__ == "__main__":
    ingest()
