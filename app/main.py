from fastapi import FastAPI

from app.routers import documents

app = FastAPI(title="AskDocs")
app.include_router(documents.router)


@app.get("/")
def root():
    return {"message": "AskDocs đang chạy"}