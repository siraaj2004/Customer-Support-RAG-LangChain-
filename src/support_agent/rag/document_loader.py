from pathlib import Path

from support_agent.rag.documents import Document


def load_document(file_path):
    path = Path(file_path)
    if path.suffix.lower() == ".txt":
        text = path.read_text(encoding="utf-8", errors="ignore")
        return [Document(page_content=text, metadata={"source": path.name})] if text.strip() else []
    if path.suffix.lower() == ".pdf":
        from pypdf import PdfReader
        docs = []
        for number, page in enumerate(PdfReader(str(path)).pages, start=1):
            text = page.extract_text() or ""
            if text.strip():
                docs.append(Document(page_content=text, metadata={"source": path.name, "page": number}))
        return docs
    raise ValueError(f"Unsupported file type: {path.suffix}")


def load_knowledge_base(directory):
    directory = Path(directory)
    docs = []
    if not directory.exists():
        return docs
    for path in sorted(directory.glob("*")):
        if path.suffix.lower() in {".txt", ".pdf"} and path.stat().st_size:
            try:
                docs.extend(load_document(path))
            except Exception:
                continue
    return docs
