from pathlib import Path

from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.vectorstores import InMemoryVectorStore


def build_store(docs_dir="docs", chunk_size=800, chunk_overlap=150):
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size, chunk_overlap=chunk_overlap
    )

    chunks = []
    for path in Path(docs_dir).glob("*.txt"):
        text = path.read_text(encoding="utf-8")
      
        chunks += splitter.create_documents([text], metadatas=[{"source": path.name}])

    print(f"Loaded {len(chunks)} chunks")

    emb = OllamaEmbeddings(model="nomic-embed-text")
    store = InMemoryVectorStore(embedding=emb)
    store.add_documents(chunks) 
    return store


if __name__ == "__main__":
    store = build_store()

    question = "How do plants convert light into chemical energy?"
    results = store.similarity_search(question, k=3)

    print(f"\nQuestion: {question}\n")
    for i, doc in enumerate(results, 1):
        print(f"--- Result {i} [{doc.metadata['source']}] ---")
        print(doc.page_content[:200].replace("\n", " "))
        print()



