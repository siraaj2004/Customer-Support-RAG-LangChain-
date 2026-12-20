from support_agent.config import CHROMA_COLLECTION, CHROMA_PATH

_store = None


def get_vector_store():
    global _store
    if _store is None:
        from langchain_chroma import Chroma
        from support_agent.rag.embeddings import get_embeddings
        _store = Chroma(collection_name=CHROMA_COLLECTION,
                        embedding_function=get_embeddings(),
                        persist_directory=CHROMA_PATH)
    return _store
