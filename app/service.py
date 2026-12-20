from app import repository
from app.schemas import DocumentCreate, DocumentOut, DocumentUpdate


class DocumentNotFound(Exception):
    pass


def create_document(data: DocumentCreate) -> DocumentOut:
    return repository.add(**data.model_dump())


def get_document(document_id: int) -> DocumentOut:
    doc = repository.get(document_id)
    if doc is None:
        raise DocumentNotFound()
    return doc


def list_documents(category: str | None, limit: int, offset: int) -> list[DocumentOut]:
    docs = repository.list_all()
    if category is not None:
        docs = [doc for doc in docs if doc.category == category]
    return docs[offset : offset + limit]


def update_document(document_id: int, data: DocumentUpdate) -> DocumentOut:
    # TODO: lấy tài liệu bằng get_document (nó tự raise DocumentNotFound nếu không có),
    # tạo bản sửa bằng model_copy và exclude_unset=True, lưu bằng repository.save, trả về bản sửa
    doc = get_document(document_id)  # không có thì tự raise DocumentNotFound
    updated = doc.model_copy(update=data.model_dump(exclude_unset=True))
    repository.save(updated)
    return updated


def delete_document(document_id: int) -> None:
    # TODO: kiểm tra tồn tại bằng get_document, rồi xóa bằng repository.remove
    get_document(document_id)  # chỉ để kiểm tra tồn tại
    repository.remove(document_id)