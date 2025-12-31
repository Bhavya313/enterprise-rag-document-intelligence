from fastapi import APIRouter, UploadFile, File
import shutil
import os

from app.services.pdf_loader import extract_text_from_pdf
from app.services.text_splitter import split_text_into_chunks
from app.services.embeddings import generate_embeddings
from app.services.vector_store import build_faiss_index

router = APIRouter()

DATA_DIR = "data/raw"


@router.post("/")
async def upload_pdf(file: UploadFile = File(...)):
    os.makedirs(DATA_DIR, exist_ok=True)

    file_path = os.path.join(DATA_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # RAG pipeline
    text = extract_text_from_pdf(file_path)
    chunks = split_text_into_chunks(text)
    embeddings = generate_embeddings(chunks)

    build_faiss_index(embeddings, chunks)

    return {"message": "Document indexed successfully"}

