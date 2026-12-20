from support_agent.rag.chunking import split_documents
from support_agent.rag.document_loader import load_document


def ingest_file(file_path):
    chunks = split_documents(load_document(file_path))
    if not chunks:
        return 0
    from langchain_core.documents import Document as LangChainDocument
    from support_agent.rag.vector_store import get_vector_store
    get_vector_store().add_documents(
        [LangChainDocument(page_content=c.page_content, metadata=c.metadata) for c in chunks])
    return len(chunks)
