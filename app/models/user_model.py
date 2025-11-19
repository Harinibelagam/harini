from sqlalchemy import Column, String
from app.database.connection import Base

class User(Base):
    __tablename__ = "users"

    email = Column(String, primary_key=True, index=True)
    fullName = Column(String, nullable=False)
    employeeId = Column(String, nullable=False, unique=True)
    password = Column(String, nullable=False)
    department = Column(String, nullable=False)
    role = Column(String, default="employee")
