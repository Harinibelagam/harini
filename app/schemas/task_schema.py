# from pydantic import BaseModel
# from datetime import datetime

# class TaskUpdateStatus(BaseModel):
#     status: str

# class TaskResponse(BaseModel):
#     id: int
#     title: str
#     description: str
#     deadline: str | None
#     assigned_to: str
#     status: str
#     created_at: datetime

#     class Config:
#         from_attributes = True



from pydantic import BaseModel
from datetime import datetime

class TaskCreate(BaseModel):
    title: str
    description: str
    deadline: str | None
    assigned_to: str

class TaskUpdateStatus(BaseModel):
    status: str

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    deadline: str | None
    assigned_to: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
