from fastapi import FastAPI

app = FastAPI(title="AskDocs")

@app.get("/")
def root():
    return {"message": "AskDocs "}