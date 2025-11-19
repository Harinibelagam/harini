from sqlalchemy import Column, Integer, String, DateTime, func
from app.database.connection import Base

class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)
    user_email = Column(String, index=True, nullable=False)
    completed = Column(Integer, default=0)
    pending = Column(Integer, default=0)
    total_tasks = Column(Integer, default=0)
    generated_at = Column(DateTime, default=func.now())
