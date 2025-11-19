from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.report_model import Report
from app.schemas.report_schema import ReportCreate, ReportResponse

router = APIRouter(prefix="/reports", tags=["Reports"])

# Save new report entry
@router.post("/create", response_model=ReportResponse)
def create_report(data: ReportCreate, db: Session = Depends(get_db)):
    report = Report(
        user_email=data.user_email,
        completed=data.completed,
        pending=data.pending,
        total_tasks=data.total_tasks
    )
    db.add(report)
    db.commit()
    db.refresh(report)
    return report


# Get all reports
@router.get("/all", response_model=list[ReportResponse])
def get_reports(db: Session = Depends(get_db)):
    return db.query(Report).order_by(Report.generated_at.desc()).all()


# Get report for a specific user
@router.get("/{email}", response_model=list[ReportResponse])
def get_user_reports(email: str, db: Session = Depends(get_db)):
    return db.query(Report).filter(Report.user_email == email).all()


from app.models.task_model import Task

@router.post("/generate", response_model=list[ReportResponse])
def generate_reports(db: Session = Depends(get_db)):
    # Get all tasks
    tasks = db.query(Task).all()

    stats = {}

    for t in tasks:
        user_email = t.assigned_to or "Unassigned"

        if user_email not in stats:
            stats[user_email] = {
                "completed": 0,
                "pending": 0,
                "total": 0
            }

        stats[user_email]["total"] += 1

        if t.status == "Completed":
            stats[user_email]["completed"] += 1
        else:
            stats[user_email]["pending"] += 1

    # Save into reports table
    reports = []
    for email, s in stats.items():
        report = Report(
            user_email=email,
            completed=s["completed"],
            pending=s["pending"],
            total_tasks=s["total"]
        )
        db.add(report)
        db.commit()
        db.refresh(report)
        reports.append(report)

    return reports        
