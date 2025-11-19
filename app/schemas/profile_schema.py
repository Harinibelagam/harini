from pydantic import BaseModel

class ProfileResponse(BaseModel):
    email: str
    fullName: str
    employeeId: str
    department: str
    role: str

    class Config:
        from_attributes = True
