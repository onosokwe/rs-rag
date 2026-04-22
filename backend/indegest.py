from pypdf import PdfReader
from docx import Document
import uuid
from db import collection


def read_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text


def read_docx(file):
    doc = Document(file)
    return "\n".join([p.text for p in doc.paragraphs])


def chunk_text(text, chunk_size=500, overlap=100):
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start+chunk_size])
        start += chunk_size - overlap
    return chunks


def ingest_file(file, filename):
    if filename.endswith(".pdf"):
        text = read_pdf(file)
    elif filename.endswith(".docx"):
        text = read_docx(file)
    else:
        raise ValueError("Unsupported file type")

    chunks = chunk_text(text)

    for chunk in chunks:
        collection.add(
            documents=[chunk],
            ids=[str(uuid.uuid4())],
            metadatas=[{"source": filename}]
        )