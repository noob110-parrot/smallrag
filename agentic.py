
from typing import TypedDict

from langchain_core.documents import Document
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, START, END

from ingestion import build_store

MAX_RETRIES = 2

store = build_store()
llm = ChatOllama(model="llama3.1:8b", temperature=0, num_ctx=8192)


class State(TypedDict):
    question: str          # the user's original question (never changes)
    query: str             # the search text actually used for retrieval
    context: list[Document]
    relevant: str          # "yes" or "no", set by grade
    retries: int           # how many rewrites so far
    answer: str


def retrieve(state: State):
    query = state.get("query") or state["question"]
    docs = store.similarity_search(query, k=4)
    return {"context": docs}


def grade(state: State):
    chunks = "\n\n".join(doc.page_content for doc in state["context"])
    prompt = (
        "You are a strict relevance grader.\n"
        "Decide if the context contains information that helps answer the question.\n"
        "Reply with exactly one word: yes or no.\n\n"
        f"Question: {state['question']}\n\n"
        f"Context:\n{chunks}"
    )
    reply = llm.invoke(prompt).content.strip().lower()
    verdict = "yes" if reply.startswith("yes") else "no"
    print(f"  [grade] relevant = {verdict}")
    return {"relevant": verdict}


def rewrite(state: State):
    retries = state.get("retries", 0) + 1
    prompt = (
        "Rewrite the question below as a better search query for a document search.\n"
        "Use different, more specific keywords. Reply with ONLY the new query.\n\n"
        f"Question: {state['question']}"
    )
    new_query = llm.invoke(prompt).content.strip()
    print(f"  [rewrite #{retries}] new query = {new_query}")
    return {"query": new_query, "retries": retries}


def route(state: State):
    if state["relevant"] == "yes":
        return "generate"
    if state.get("retries", 0) >= MAX_RETRIES:
        return "generate"   # give up searching; generate will say "I don't know"
    return "rewrite"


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


graph = StateGraph(State)
graph.add_node("retrieve", retrieve)
graph.add_node("grade", grade)
graph.add_node("rewrite", rewrite)
graph.add_node("generate", generate)

graph.add_edge(START, "retrieve")
graph.add_edge("retrieve", "grade")
graph.add_conditional_edges("grade", route, {"generate": "generate", "rewrite": "rewrite"})
graph.add_edge("rewrite", "retrieve")
graph.add_edge("generate", END)

app = graph.compile()


if __name__ == "__main__":
    result = app.invoke({"question": "How do plants convert light into chemical energy?", "retries": 0})
    print("\nAnswer:", result["answer"])
    print("Retries used:", result["retries"])
