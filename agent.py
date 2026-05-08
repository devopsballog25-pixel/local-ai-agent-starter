"""Local AI agent — answers questions about documents using chroma + llama_index + litellm + ollama."""
import os
import sys
import chromadb
from llama_index.core import VectorStoreIndex, StorageContext, Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.llms.litellm import LiteLLM

# Use local HuggingFace embeddings — no API key required
Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")

CHROMA_PATH = os.environ.get("CHROMA_PATH", "./data/chroma")
CHROMA_COLLECTION = "documents"
OLLAMA_BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "llama3.2")


def get_index():
    chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = chroma_client.get_or_create_collection(CHROMA_COLLECTION)
    vector_store = ChromaVectorStore(chroma_collection=collection)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)
    return VectorStoreIndex.from_vector_store(vector_store, storage_context=storage_context)


def answer(question: str) -> str:
    llm = LiteLLM(
        model=f"ollama/{OLLAMA_MODEL}",
        api_base=OLLAMA_BASE_URL,
    )
    index = get_index()
    query_engine = index.as_query_engine(llm=llm)
    response = query_engine.query(question)
    return str(response)


def run_ingest():
    from ingest import ingest
    ingest()


def main():
    args = sys.argv[1:]

    if not args:
        print("Usage: python agent.py \"Your question here\"")
        print("       python agent.py --ingest")
        sys.exit(1)

    if args[0] == "--ingest":
        run_ingest()
        return

    # Auto-ingest on first run if chroma store is empty
    chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = chroma_client.get_or_create_collection(CHROMA_COLLECTION)
    if collection.count() == 0:
        print("No documents indexed. Running ingestion first...")
        run_ingest()

    question = " ".join(args)
    print(f"\nQuestion: {question}")
    print("\nSearching documents...\n")
    response = answer(question)
    print(f"Answer: {response}")


if __name__ == "__main__":
    main()
