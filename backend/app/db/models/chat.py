from sqlalchemy import Column, String, DateTime, Integer, ForeignKey
from datetime import datetime
from .base import Base

class ChatLog(Base):
    __tablename__ = "chat_logs"

    id = Column(Integer, primary_key=True)
    workflow_id = Column(String)
    user_query = Column(String)
    response = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
