import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from support_agent.config import KNOWLEDGE_BASE_DIR
from support_agent.rag.chunking import split_documents
from support_agent.rag.document_loader import load_knowledge_base


def main():
    documents = load_knowledge_base(KNOWLEDGE_BASE_DIR)
    if not documents:
        raise SystemExit(f"No readable PDF/TXT files in {KNOWLEDGE_BASE_DIR}")
    chunks = split_documents(documents)
    try:
        from langchain_core.documents import Document as LangChainDocument
        from support_agent.rag.vector_store import get_vector_store
        get_vector_store().add_documents(
            [LangChainDocument(page_content=c.page_content, metadata=c.metadata) for c in chunks])
        print(f"Ingested {len(documents)} documents into {len(chunks)} ChromaDB chunks.")
    except ImportError as exc:
        raise SystemExit(f"Missing dependency ({exc.name}). Run: pip install -e .")


if __name__ == "__main__":
    main()
