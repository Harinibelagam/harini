


# from fastapi import APIRouter, Depends
# from sqlalchemy.orm import Session
# from passlib.context import CryptContext
# from pydantic import BaseModel, EmailStr

# from app.database.connection import SessionLocal
# from app.models.user_model import User
# from app.models.profile_model import Profile
# from app.schemas.user_schema import UserCreate, UserResponse
# from app.schemas.profile_schema import ProfileResponse
# from app.utils.response_format import success, error
# from app.models.employee_model import Employee

# router = APIRouter(prefix="/auth", tags=["Auth"])

# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# def hash_password(password: str):
#     password = password.strip()
#     password_bytes = password.encode("utf-8")[:72]
#     return pwd_context.hash(password_bytes)


# def verify_password(plain: str, hashed: str):
#     plain = plain.strip()
#     plain_bytes = plain.encode("utf-8")[:72]
#     return pwd_context.verify(plain_bytes, hashed)


# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()


# # ==================== SIGNUP ==================== #
# @router.post("/signup")
# def signup(user: UserCreate, db: Session = Depends(get_db)):
#     if not isinstance(user.password, str):
#         return error("Password must be a string")

#     if len(user.password) < 4:
#         return error("Password must be at least 4 characters")

#     if len(user.password) > 72:
#         return error("Password must not exceed 72 characters")

#     existing = db.query(User).filter(
#         (User.email == user.email.lower()) |
#         (User.employeeId == user.employeeId)
#     ).first()

#     if existing:
#         return error("Employee already exists!")

#     if user.email.lower() == "admin@gmail.com":
#         return error("Admin cannot register here!")

#     hashed = hash_password(user.password)

#     new_user = User(
#         email=user.email.lower(),
#         fullName=user.fullName,
#         employeeId=user.employeeId,
#         department=user.department,
#         password=hashed,
#         role="employee"
#     )

#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)

#     # Create Profile
#     new_profile = Profile(
#         user_email=new_user.email,
#         fullName=new_user.fullName,
#         employeeId=new_user.employeeId,
#         department=new_user.department,
#         role=new_user.role
#     )

#     db.add(new_profile)
#     db.commit()

#     return success("Signup successful!", UserResponse.model_validate(new_user))


# # ==================== LOGIN ==================== #
# class LoginRequest(BaseModel):
#     email: EmailStr
#     password: str


# # @router.post("/login")
# # def login(data: LoginRequest, db: Session = Depends(get_db)):
# #     user = db.query(User).filter(User.email == data.email.lower()).first()

# #     if not user:
# #         return error("User not found!")

# #     if not verify_password(data.password, user.password):
# #         return error("Incorrect password!")

# #     return success("Login successful!", UserResponse.model_validate(user))

# @router.post("/login")
# def login(data: LoginRequest, db: Session = Depends(get_db)):

#     # ---- STATIC ADMIN LOGIN ---- #
#     if data.email.lower() == "admin@gmail.com" and data.password == "123456":
#         admin_data = {
#             "email": "admin@gmail.com",
#             "fullName": "Admin",
#             "employeeId": "ADMIN001",
#             "department": "Management",
#             "role": "admin"
#         }
#         return success("Admin login successful!", admin_data)

#     # ---- NORMAL USER LOGIN ---- #
#     user = db.query(User).filter(User.email == data.email.lower()).first()

#     if not user:
#         return error("User not found!")

#     if not verify_password(data.password, user.password):
#         return error("Incorrect password!")

#     return success("Login successful!", UserResponse.model_validate(user))

# # ================= PROFILE APIS ================= #

# @router.get("/profile/{email}")
# def get_profile(email: str, db: Session = Depends(get_db)):
#     profile = db.query(Profile).filter(Profile.user_email == email.lower()).first()
#     if not profile:
#         return error("Profile not found!")

#     return success("Profile fetched", ProfileResponse(
#         email=profile.user_email,
#         fullName=profile.fullName,
#         employeeId=profile.employeeId,
#         department=profile.department,
#         role=profile.role
#     ))


# class ProfileUpdate(BaseModel):
#     fullName: str
#     department: str


# @router.put("/profile/{email}")
# def update_profile(email: str, data: ProfileUpdate, db: Session = Depends(get_db)):
#     profile = db.query(Profile).filter(Profile.user_email == email.lower()).first()
#     if not profile:
#         return error("Profile not found!")

#     profile.fullName = data.fullName
#     profile.department = data.department

#     db.commit()
#     db.refresh(profile)

#     return success("Profile updated!", ProfileResponse(
#         email=profile.user_email,
#         fullName=profile.fullName,
#         employeeId=profile.employeeId,
#         department=profile.department,
#         role=profile.role
#     ))


from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from pydantic import BaseModel, EmailStr

from app.database.connection import SessionLocal
from app.models.user_model import User
from app.models.profile_model import Profile
from app.models.employee_model import Employee
from app.schemas.user_schema import UserCreate, UserResponse
from app.schemas.profile_schema import ProfileResponse
from app.utils.response_format import success, error

router = APIRouter(prefix="/auth", tags=["Auth"])

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str):
    password = password.strip()
    password_bytes = password.encode("utf-8")[:72]
    return pwd_context.hash(password_bytes)


def verify_password(plain: str, hashed: str):
    plain = plain.strip()
    plain_bytes = plain.encode("utf-8")[:72]
    return pwd_context.verify(plain_bytes, hashed)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ==================== SIGNUP ==================== #
@router.post("/signup")
def signup(user: UserCreate, db: Session = Depends(get_db)):
    if not isinstance(user.password, str):
        return error("Password must be a string")

    if len(user.password) < 4:
        return error("Password must be at least 4 characters")

    if len(user.password) > 72:
        return error("Password must not exceed 72 characters")

    existing = db.query(User).filter(
        (User.email == user.email.lower()) |
        (User.employeeId == user.employeeId)
    ).first()

    if existing:
        return error("Employee already exists!")

    if user.email.lower() == "admin@gmail.com":
        return error("Admin cannot register here!")

    hashed = hash_password(user.password)

    new_user = User(
        email=user.email.lower(),
        fullName=user.fullName,
        employeeId=user.employeeId,
        department=user.department,
        password=hashed,
        role="employee"
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # Create Profile
    new_profile = Profile(
        user_email=new_user.email,
        fullName=new_user.fullName,
        employeeId=new_user.employeeId,
        department=new_user.department,
        role=new_user.role
    )

    db.add(new_profile)
    db.commit()

    # ==============================
    # ADD EMPLOYEE TO EMPLOYEES TABLE
    # ==============================
    new_employee = Employee(
        full_name=new_user.fullName,
        email=new_user.email,
        department=new_user.department
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return success("Signup successful!", UserResponse.model_validate(new_user))


# ==================== LOGIN ==================== #
class LoginRequest(BaseModel):
    email: EmailStr
    password: str


@router.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):

    # ---- STATIC ADMIN LOGIN ---- #
    if data.email.lower() == "admin@gmail.com" and data.password == "123456":
        admin_data = {
            "email": "admin@gmail.com",
            "fullName": "Admin",
            "employeeId": "ADMIN001",
            "department": "Management",
            "role": "admin"
        }
        return success("Admin login successful!", admin_data)

    # ---- NORMAL USER LOGIN ---- #
    user = db.query(User).filter(User.email == data.email.lower()).first()

    if not user:
        return error("User not found!")

    if not verify_password(data.password, user.password):
        return error("Incorrect password!")

    return success("Login successful!", UserResponse.model_validate(user))


# ================= PROFILE APIS ================= #

@router.get("/profile/{email}")
def get_profile(email: str, db: Session = Depends(get_db)):
    profile = db.query(Profile).filter(Profile.user_email == email.lower()).first()
    if not profile:
        return error("Profile not found!")

    return success("Profile fetched", ProfileResponse(
        email=profile.user_email,
        fullName=profile.fullName,
        employeeId=profile.employeeId,
        department=profile.department,
        role=profile.role
    ))


class ProfileUpdate(BaseModel):
    fullName: str
    department: str


@router.put("/profile/{email}")
def update_profile(email: str, data: ProfileUpdate, db: Session = Depends(get_db)):
    profile = db.query(Profile).filter(Profile.user_email == email.lower()).first()
    if not profile:
        return error("Profile not found!")

    profile.fullName = data.fullName
    profile.department = data.department

    db.commit()
    db.refresh(profile)

    return success("Profile updated!", ProfileResponse(
        email=profile.user_email,
        fullName=profile.fullName,
        employeeId=profile.employeeId,
        department=profile.department,
        role=profile.role
    ))
