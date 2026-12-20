from fastapi import APIRouter, HTTPException, Query

from app import service
from app.schemas import DocumentCreate, DocumentOut, DocumentUpdate

router = APIRouter(prefix="/documents", tags=["documents"])

NOT_FOUND = "Không tìm thấy tài liệu"


@router.post("", status_code=201)
def create_document(data: DocumentCreate) -> DocumentOut:
    return service.create_document(data)


@router.get("/{document_id}")
def get_document(document_id: int) -> DocumentOut:
    try:
        return service.get_document(document_id)
    except service.DocumentNotFound:
        raise HTTPException(status_code=404, detail=NOT_FOUND)


@router.get("")
def list_documents(
    category: str | None = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
) -> list[DocumentOut]:
    return service.list_documents(category, limit, offset)


@router.patch("/{document_id}")
def update_document(document_id: int, data: DocumentUpdate) -> DocumentOut:
    try:
        return service.update_document(document_id, data)
    except service.DocumentNotFound:
        raise HTTPException(status_code=404, detail=NOT_FOUND)


@router.delete("/{document_id}", status_code=204)
def delete_document(document_id: int) -> None:
    try:
        service.delete_document(document_id)
    except service.DocumentNotFound:
        raise HTTPException(status_code=404, detail=NOT_FOUND)