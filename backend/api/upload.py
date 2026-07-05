from fastapi import APIRouter, UploadFile, File, HTTPException
import os
import shutil

from services.document_processor import process_document

router = APIRouter()

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename.endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = process_document(
        file_path=file_path,
        filename=file.filename
    )

    return {
        "filename": file.filename,
        **result,
        "message": "Document processed successfully!"
    }