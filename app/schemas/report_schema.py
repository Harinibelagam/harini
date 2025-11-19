from pydantic import BaseModel

class ReportCreate(BaseModel):
    user_email: str
    completed: int
    pending: int
    total_tasks: int

class ReportResponse(BaseModel):
    id: int
    user_email: str
    completed: int
    pending: int
    total_tasks: int
    generated_at: str

    class Config:
        orm_mode = True
