from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.employee_model import Employee
from app.schemas.employee_schema import EmployeeCreate, EmployeeResponse

router = APIRouter(prefix="/employees", tags=["Employees"])


# CREATE EMPLOYEE
@router.post("/create", response_model=EmployeeResponse)
def create_employee(data: EmployeeCreate, db: Session = Depends(get_db)):
    existing = db.query(Employee).filter(Employee.email == data.email).first()
    if existing:
        return {"success": False, "message": "Employee already exists"}

    new_emp = Employee(
        full_name=data.full_name,
        email=data.email,
        department=data.department
    )

    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)

    return {"success": True, "data": new_emp}


# FETCH ALL EMPLOYEES
@router.get("/all", response_model=list[EmployeeResponse])
def get_all_employees(db: Session = Depends(get_db)):
    employees = db.query(Employee).all()
    return employees


# FETCH ONE EMPLOYEE BY EMAIL
@router.get("/{email}", response_model=EmployeeResponse)
def get_employee(email: str, db: Session = Depends(get_db)):
    emp = db.query(Employee).filter(Employee.email == email).first()

    if not emp:
        return {"success": False, "message": "Employee not found"}

    return emp


# DELETE EMPLOYEE
@router.delete("/{email}")
def delete_employee(email: str, db: Session = Depends(get_db)):
    emp = db.query(Employee).filter(Employee.email == email).first()

    if not emp:
        return {"success": False, "message": "Employee not found"}

    db.delete(emp)
    db.commit()

    return {"success": True, "message": "Employee deleted"}
