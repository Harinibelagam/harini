from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.connection import SessionLocal
from app.models.task_activity_model import TaskActivity
from app.schemas.task_activity_schema import TaskActivityCreate, TaskActivityResponse
from app.utils.response_format import success, error

router = APIRouter(prefix="/task-activity", tags=["Task Activity"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def add_log(data: TaskActivityCreate, db: Session = Depends(get_db)):
    log = TaskActivity(**data.dict())
    db.add(log)
    db.commit()
    db.refresh(log)
    return success("Activity logged", TaskActivityResponse.model_validate(log))

@router.get("/{task_id}")
def get_logs(task_id: int, db: Session = Depends(get_db)):
    logs = db.query(TaskActivity).filter(TaskActivity.task_id == task_id).all()
    return success("History fetched", [TaskActivityResponse.model_validate(l) for l in logs])
