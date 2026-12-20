from support_agent.rag.retriever import tokens


def grade_documents(state):
    question_tokens = tokens(state["question"])
    relevant = [doc for doc in state.get("documents", [])
                if question_tokens & tokens(doc.page_content)]
    return {"documents": relevant}
