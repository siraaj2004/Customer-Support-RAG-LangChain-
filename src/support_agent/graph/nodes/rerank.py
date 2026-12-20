from support_agent.rag.reranker import rerank_documents as _rerank


def rerank_node(state):
    return {"documents": _rerank(state["question"], state.get("documents", []))}
