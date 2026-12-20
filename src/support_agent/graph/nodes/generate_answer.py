import re

from support_agent.rag.retriever import tokens
from support_agent.security.pii_redaction import redact_pii
from support_agent.services.llm_service import get_llm


def _extractive_answer(question, documents):
    question_tokens = tokens(question)
    sentences = []
    for doc in documents:
        sentences.extend(s.strip() for s in re.split(r"(?<=[.!?])\s+", doc.page_content) if s.strip())
    if not sentences:
        return ""
    best = max(sentences, key=lambda s: len(question_tokens & tokens(s)))
    return best


def generate_answer(state):
    documents = state.get("documents", [])
    context = "\n".join(doc.page_content for doc in documents)
    sources = sorted({doc.metadata.get("source", "knowledge_base") for doc in documents})
    llm = get_llm()
    if llm is not None:
        try:
            response = llm.invoke(
                "Answer the customer using only this context. If the context does not "
                f"answer the question, say so clearly.\n\nContext:\n{context}\n\n"
                f"Question: {state['question']}")
            answer = response.content if hasattr(response, "content") else str(response)
            return {"answer": redact_pii(answer), "sources": sources}
        except Exception:
            pass
    return {"answer": redact_pii(_extractive_answer(state["question"], documents)), "sources": sources}
