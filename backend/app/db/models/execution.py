from sqlalchemy import Column, String, Integer
from app.db.base import Base


class Document(Base):
    __tablename__ = "documents"

    id = Column(String, primary_key=True)
    filename = Column(String, nullable=False)
    chunks = Column(Integer, nullable=False)
