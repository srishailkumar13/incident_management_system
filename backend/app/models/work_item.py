from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.core.db import Base
class WorkItem(Base):
    __tablename__ = "work_items"
    id = Column(Integer, primary_key=True, index=True)
    component_id = Column(String, index=True)
    status = Column(String, default="OPEN")
    created_at = Column(DateTime, default=datetime.utcnow)