from fastapi import FastAPI, HTTPException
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