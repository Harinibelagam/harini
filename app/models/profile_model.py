from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database.connection import Base

class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_email = Column(String, ForeignKey("users.email"), unique=True)

    fullName = Column(String, nullable=False)
    employeeId = Column(String, nullable=False)
    department = Column(String, nullable=False)
    role = Column(String, default="employee")

    user = relationship("User")
