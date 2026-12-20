from support_agent.rag.retriever import retrieve


def retrieve_documents(state):
    return {"documents": retrieve(state["question"])}
