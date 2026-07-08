from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import engine, get_db, Base
from models import Document
import schemas
from service import DocumentService

# Tạo bảng
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Learning Document Management API", version="1.0.0")


# GET - Lấy danh sách tài liệu
@app.get("/documents", response_model=list[schemas.Document])
def get_documents(db: Session = Depends(get_db)):
    documents = DocumentService.get_all_documents(db)
    return documents


# POST - Thêm tài liệu mới
@app.post(
    "/documents", response_model=schemas.Document, status_code=status.HTTP_201_CREATED
)
def create_document(document: schemas.DocumentCreate, db: Session = Depends(get_db)):
    return DocumentService.create_document(db, document)


# DELETE - Xóa tài liệu
@app.delete("/documents/{document_id}", response_model=schemas.Document)
def delete_document(document_id: int, db: Session = Depends(get_db)):
    db_document = DocumentService.delete_document(db, document_id)
    if not db_document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Document with id {document_id} not found",
        )
    return db_document


@app.get("/")
def read_root():
    return {"message": "Welcome to Learning Document Management API"}
