from typing import TypedDict

from langchain_core.documents import Document
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, START, END

from ingestion import build_store

# Built once at startup: embeds all chunks and keeps them in memory.
store = build_store()
llm = ChatOllama(model="llama3.1:8b", temperature=0, num_ctx=8192)


# 1. State: the data that flows between nodes
class State(TypedDict):
    question: str
    context: list[Document]
    answer: str


# 2. Nodes: each returns only the keys it changes
def retrieve(state: State):
    docs = store.similarity_search(state["question"], k=4)
    return {"context": docs}


def generate(state: State):
    context_text = "\n\n".join(
        f"[{doc.metadata['source']}]\n{doc.page_content}"
        for doc in state["context"]
    )

    system_prompt = (
        "Answer the question using ONLY the context below.\n"
        "Cite the source filename in brackets, e.g. [photosynthesis.txt].\n"
        "If the answer is not in the context, reply exactly: "
        "I don't know based on the provided documents.\n\n"
        f"Context:\n{context_text}"
    )

    reply = llm.invoke([
        ("system", system_prompt),
        ("human", state["question"]),
    ])
    return {"answer": reply.content}


# 3. Wire the graph: START -> retrieve -> generate -> END
graph = StateGraph(State)
graph.add_node("retrieve", retrieve)
graph.add_node("generate", generate)
graph.add_edge(START, "retrieve")
graph.add_edge("retrieve", "generate")
graph.add_edge("generate", END)

app = graph.compile()


if __name__ == "__main__":
    result = app.invoke({"question": "How do plants convert light into chemical energy?"})
    print(result["answer"])