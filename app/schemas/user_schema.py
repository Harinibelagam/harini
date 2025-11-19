# from pydantic import BaseModel, EmailStr

# class UserCreate(BaseModel):
#     fullName: str
#     employeeId: str
#     email: EmailStr
#     password: str
#     department: str

# class UserResponse(BaseModel):
#     email: EmailStr
#     fullName: str
#     employeeId: str
#     department: str
#     role: str

#     class Config:
#         orm_mode = True


from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    fullName: str
    employeeId: str
    email: EmailStr
    password: str
    department: str

class UserResponse(BaseModel):
    email: EmailStr
    fullName: str
    employeeId: str
    department: str
    role: str

    class Config:
        from_attributes = True   # required for Pydantic v2

