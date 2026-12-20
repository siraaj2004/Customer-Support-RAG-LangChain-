import re
from pathlib import Path

from support_agent.config import CHROMA_PATH, KNOWLEDGE_BASE_DIR, RETRIEVAL_K
from support_agent.rag.chunking import split_documents
from support_agent.rag.document_loader import load_knowledge_base
from support_agent.rag.documents import Document

STOP = {"what", "is", "the", "how", "can", "i", "do", "does", "a", "an", "to", "of", "for", "my", "me"}


def tokens(text):
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP}


def lexical_search(question, k=RETRIEVAL_K):
    chunks = split_documents(load_knowledge_base(KNOWLEDGE_BASE_DIR))
    q = tokens(question)
    scored = []
    for chunk in chunks:
        overlap = len(q & tokens(chunk.page_content))
        if overlap:
            scored.append((overlap, chunk))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [chunk for _, chunk in scored[:k]]


def retrieve(question, k=RETRIEVAL_K):
    """Use ChromaDB when an ingested index exists; otherwise lexical FAQ search."""
    if (Path(CHROMA_PATH) / "chroma.sqlite3").exists():
        try:
            from support_agent.rag.vector_store import get_vector_store
            docs = get_vector_store().similarity_search(question, k=k)
            if docs:
                return [Document(page_content=d.page_content, metadata=dict(d.metadata)) for d in docs]
        except Exception:
            pass
    return lexical_search(question, k=k)
