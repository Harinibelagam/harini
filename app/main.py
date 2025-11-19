# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from app.database.connection import engine, Base

# # IMPORTANT: This import forces SQLAlchemy to load all models before table creation
# from app.database import base  

# from app.routes.auth_routes import router as auth_router

# # Create FastAPI app
# app = FastAPI(title="Employee Task Manager API")

# # Add CORS middleware
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],  # React dev server
#     allow_credentials=True,
#     allow_methods=["*"],  # Allows all methods
#     allow_headers=["*"],  # Allows all headers
# )

# # Create tables in database
# Base.metadata.create_all(bind=engine)

# # Include routes
# app.include_router(auth_router)

# @app.get("/")
# def root():
#     return {"message": "Backend running successfully!"}




from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database.connection import engine, Base
from app.database import base  
from app.routes.auth_routes import router as auth_router
from app.routes.task_routes import router as task_router   # <-- ADD THIS
from app.routes.task_activity_routes import router as activity_router
from app.routes.employee_routes import router as employee_router
from app.routes.report_routes import router as report_router

app = FastAPI(title="Employee Task Manager API")

origins = ["http://localhost:3000", "http://127.0.0.1:3000"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(task_router)
app.include_router(activity_router)
app.include_router(employee_router)    # <-- ADD THIS
app.include_router(report_router)

@app.get("/")
def root():
    return {"message": "Backend running successfully!"}
