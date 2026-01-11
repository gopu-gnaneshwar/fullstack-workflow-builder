from app.db.session import engine
from app.db.models.base import Base
from app.db.models.document import Document
from app.db.models.workflow import Workflow
from app.db.models.chat import ChatLog

Base.metadata.create_all(bind=engine)
print("✅ Tables created successfully")
