from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.connection import SessionLocal
from app.models.task_model import Task
from app.schemas.task_schema import TaskCreate, TaskUpdateStatus, TaskResponse
from app.utils.response_format import success, error

router = APIRouter(prefix="/tasks", tags=["Tasks"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_task(data: TaskCreate, db: Session = Depends(get_db)):
    task = Task(
        title=data.title,
        description=data.description,
        deadline=data.deadline,
        assigned_to=data.assigned_to.lower()
    )
    db.add(task)
    db.commit()
    db.refresh(task)

    return success("Task created!", TaskResponse.model_validate(task))

@router.get("/{email}")
def get_tasks(email: str, db: Session = Depends(get_db)):
    # tasks = db.query(Task).filter(Task.assigned_to == email.lower()).all()
    tasks = db.query(Task).all()
    return success("Tasks fetched", [TaskResponse.model_validate(t) for t in tasks])

@router.put("/update-status/{task_id}")
def update_task(task_id: int, data: TaskUpdateStatus, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        return error("Task not found!")

    task.status = data.status
    db.commit()
    db.refresh(task)
    return success("Task updated!", TaskResponse.model_validate(task))
@router.delete("/delete/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    
    if not task:
        return error("Task not found!")

    db.delete(task)
    db.commit()
    return success("Task deleted", None)
