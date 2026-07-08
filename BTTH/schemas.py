from pydantic import BaseModel


class DocumentBase(BaseModel):
    title: str
    subject: str
    document_type: str
    file_url: str


class DocumentCreate(DocumentBase):
    pass


class Document(DocumentBase):
    id: int

    class Config:
        from_attributes = True
