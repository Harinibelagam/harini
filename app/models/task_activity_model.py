from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from app.database.connection import Base

class TaskActivity(Base):
    __tablename__ = "task_activity"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    task_id = Column(Integer, ForeignKey("tasks.id"), nullable=False)
    action = Column(String, nullable=False)  # e.g. Pending, Requested, Approved, Rejected
    done_by = Column(String, nullable=False) # email of admin or employee
    remarks = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
