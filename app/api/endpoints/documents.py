from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from typing import List
import os
import tempfile
import shutil

from app.core.database import get_db
from app.services.document_service import DocumentService
from app.schemas.document import DocumentResponse

router = APIRouter()

@router.post("/upload", response_model=DocumentResponse)
def upload_document(
    file: UploadFile = File(...), 
    db: Session = Depends(get_db)
):
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")
        
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            shutil.copyfileobj(file.file, tmp)
            tmp_path = tmp.name

        service = DocumentService(db)
        doc = service.process_document(file_path=tmp_path, filename=file.filename, title=file.filename)
        
        os.remove(tmp_path)
        
        return doc
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{document_id}", response_model=DocumentResponse)
def get_document(document_id: int, db: Session = Depends(get_db)):
    service = DocumentService(db)
    doc = service.get_document(document_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return doc

@router.get("/", response_model=List[DocumentResponse])
def get_documents(limit: int = 100, offset: int = 0, db: Session = Depends(get_db)):
    service = DocumentService(db)
    return service.get_documents(limit=limit, offset=offset)

@router.get("/versions/{version_id}/tree")
def get_version_tree(version_id: int, db: Session = Depends(get_db)):
    service = DocumentService(db)
    return service.get_version_tree(version_id)
