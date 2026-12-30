from langchain_ollama import ChatOllama, OllamaEmbeddings

llm = ChatOllama(model="llama3.1:8b", temperature=0)
reply = llm.invoke("Say hi in five words")
print(reply.content)

emb = OllamaEmbeddings(model="nomic-embed-text")
vector = emb.embed_query("hello")
print(len(vector))