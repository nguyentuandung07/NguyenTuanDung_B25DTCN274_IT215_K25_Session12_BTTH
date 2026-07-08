from sqlalchemy.orm import Session
from models import Document
from schemas import DocumentCreate


class DocumentService:
    @staticmethod
    def get_all_documents(db: Session):
        return db.query(Document).all()

    @staticmethod
    def create_document(db: Session, document: DocumentCreate):
        db_document = Document(
            title=document.title,
            subject=document.subject,
            document_type=document.document_type,
            file_url=document.file_url,
        )
        db.add(db_document)
        db.commit()
        db.refresh(db_document)
        return db_document

    @staticmethod
    def delete_document(db: Session, document_id: int):
        db_document = db.query(Document).filter(Document.id == document_id).first()
        if not db_document:
            return None
        db.delete(db_document)
        db.commit()
        return db_document
