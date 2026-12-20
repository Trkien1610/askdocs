from app.schemas import DocumentOut

_documents: dict[int, DocumentOut] = {}
_next_id = 1


def add(title: str, content: str, category: str) -> DocumentOut:
    global _next_id
    doc = DocumentOut(id=_next_id, title=title, content=content, category=category)
    _documents[doc.id] = doc
    _next_id += 1
    return doc


def get(document_id: int) -> DocumentOut | None:
    return _documents.get(document_id)


def list_all() -> list[DocumentOut]:
    return list(_documents.values())


def save(doc: DocumentOut) -> None:
    _documents[doc.id] = doc


def remove(document_id: int) -> None:
    del _documents[document_id]