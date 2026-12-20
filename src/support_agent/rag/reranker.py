import os

from support_agent.rag.retriever import tokens


def rerank_documents(question, documents, top_k=3):
    if not documents:
        return []
    if os.getenv("USE_CROSS_ENCODER") == "1":
        try:
            from sentence_transformers import CrossEncoder
            model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L6-v2")
            scores = model.predict([(question, d.page_content) for d in documents])
            ranked = sorted(zip(scores, documents), key=lambda item: item[0], reverse=True)
            return [doc for _, doc in ranked[:top_k]]
        except Exception:
            pass
    q = tokens(question)
    ranked = sorted(documents, key=lambda d: len(q & tokens(d.page_content)), reverse=True)
    return ranked[:top_k]
