from fastapi import FastAPI, UploadFile, File
from ingest import ingest_file
from rag import query_rag

app = FastAPI()


@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    content = await file.read()
    ingest_file(file.file, file.filename)
    return {"status": "uploaded"}


@app.post("/chat")
async def chat(query: str):
    answer = query_rag(query)
    return {"answer": answer}