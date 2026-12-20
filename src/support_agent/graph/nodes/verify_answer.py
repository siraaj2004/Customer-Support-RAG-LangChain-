from support_agent.rag.retriever import tokens


def verify_answer(state):
    answer = state.get("answer", "")
    if not answer:
        return {"verified": False}
    context_tokens = set()
    for doc in state.get("documents", []):
        context_tokens |= tokens(doc.page_content)
    answer_tokens = tokens(answer)
    if not answer_tokens:
        return {"verified": False}
    overlap = len(answer_tokens & context_tokens) / len(answer_tokens)
    return {"verified": overlap >= 0.4}
