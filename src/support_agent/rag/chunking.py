from support_agent.rag.documents import Document


def split_text(text, chunk_size=500, chunk_overlap=50):
    text = " ".join(text.split())
    if not text:
        return []
    if chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be smaller than chunk_size")
    chunks, start = [], 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        if end < len(text):
            boundary = text.rfind(". ", start, end)
            if boundary > start:
                end = boundary + 1
        chunks.append(text[start:end].strip())
        if end >= len(text):
            break
        start = max(end - chunk_overlap, start + 1)
    return [c for c in chunks if c]


def split_documents(documents, chunk_size=500, chunk_overlap=50):
    chunks = []
    for doc in documents:
        for piece in split_text(doc.page_content, chunk_size, chunk_overlap):
            chunks.append(Document(page_content=piece, metadata=dict(doc.metadata)))
    return chunks
