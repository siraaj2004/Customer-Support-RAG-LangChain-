def format_citations(documents):
    citations = []
    for doc in documents:
        source = doc.metadata.get("source", "knowledge_base")
        page = doc.metadata.get("page")
        citations.append(f"{source} (page {page})" if page else source)
    return sorted(set(citations))
