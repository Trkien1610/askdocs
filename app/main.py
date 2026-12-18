from fastapi import FastAPI, HTTPException, Query   
from pydantic import BaseModel, Field

app = FastAPI(title="AskDocs")


class DocumentCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    content: str = Field(min_length=1)
    category: str


class DocumentOut(DocumentCreate):
    id: int


documents: dict[int, DocumentOut] = {}


@app.get("/")
def root():
    return {"message": "AskDocs đang chạy"}

next_id = 1
@app.post("/documents", status_code=201)
def create_document(data: DocumentCreate) -> DocumentOut:
    global next_id
    doc = DocumentOut(id=next_id, **data.model_dump())
    documents[doc.id] = doc
    next_id += 1
    return doc


@app.get("/documents/{document_id}")
def get_document(document_id: int) -> DocumentOut:
    doc = documents.get(document_id)
    if doc is None:
        raise HTTPException(status_code=404, detail="Không tìm thấy tài liệu")
    return doc

@app.get("/documents")
def list_documents(
    category: str | None = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
) -> list[DocumentOut]:
    result = list(documents.values())
    if category is not None:
        result = [doc for doc in result if doc.category == category]
    return result[offset : offset + limit]

@app.delete("/documents/{document_id}", status_code=204)
def delete_document(document_id: int)->None:
    doc= documents.get(document_id)
    if doc is None:
        raise HTTPException(status_code=404, detail="Không tìm thấy tài liệu")
    del documents[document_id]

class DocumentUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    content: str | None = Field(default=None, min_length=1)
    category: str | None = None

@app.patch("/documents/{document_id}")
def update_document(document_id: int, data: DocumentUpdate) -> DocumentOut:
    doc = documents.get(document_id)
    if doc is None:
        raise HTTPException(status_code=404, detail="Không tìm thấy tài liệu")
    changes = data.model_dump(exclude_unset=True)
    updated = doc.model_copy(update=changes)
    documents[document_id] = updated
    return updated