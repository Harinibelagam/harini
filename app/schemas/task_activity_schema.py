from pydantic import BaseModel
from datetime import datetime

class TaskActivityCreate(BaseModel):
    task_id: int
    action: str
    done_by: str
    remarks: str | None = None

class TaskActivityResponse(BaseModel):
    id: int
    task_id: int
    action: str
    done_by: str
    remarks: str | None
    created_at: datetime

    class Config:
        from_attributes = True
