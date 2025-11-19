from pydantic import BaseModel, EmailStr
from datetime import datetime

class EmployeeCreate(BaseModel):
    full_name: str
    email: EmailStr
    department: str

class EmployeeResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    department: str
    created_at: datetime

    class Config:
        orm_mode = True
