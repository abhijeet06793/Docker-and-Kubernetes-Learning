from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from typing import List, Optional
import os

app = FastAPI()

# Enable CORS for Streamlit frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database configuration
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/studentdb"
)

# SQLAlchemy setup
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Database model
class StudentDB(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    age = Column(Integer, nullable=False)
    course = Column(String, nullable=False)
    phone = Column(String, nullable=True)

# Create tables
Base.metadata.create_all(bind=engine)

# Pydantic models
class Student(BaseModel):
    name: str
    email: str
    age: int
    course: str
    phone: Optional[str] = None

class StudentResponse(Student):
    id: int

    class Config:
        from_attributes = True

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# API Routes
@app.get("/")
async def read_root():
    """Root endpoint"""
    return {"message": "Student Management API", "status": "running", "database": "PostgreSQL"}

@app.post("/api/students", response_model=StudentResponse)
async def create_student(student: Student):
    """Create a new student"""
    db = SessionLocal()
    try:
        # Check if email already exists
        existing_student = db.query(StudentDB).filter(StudentDB.email == student.email).first()
        if existing_student:
            raise HTTPException(status_code=400, detail="Email already exists")
        
        db_student = StudentDB(
            name=student.name,
            email=student.email,
            age=student.age,
            course=student.course,
            phone=student.phone
        )
        db.add(db_student)
        db.commit()
        db.refresh(db_student)
        return db_student
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()

@app.get("/api/students", response_model=List[StudentResponse])
async def get_students():
    """Get all students"""
    db = SessionLocal()
    try:
        students = db.query(StudentDB).all()
        return students
    finally:
        db.close()

@app.get("/api/students/{student_id}", response_model=StudentResponse)
async def get_student(student_id: int):
    """Get a specific student by ID"""
    db = SessionLocal()
    try:
        student = db.query(StudentDB).filter(StudentDB.id == student_id).first()
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")
        return student
    finally:
        db.close()

@app.put("/api/students/{student_id}", response_model=StudentResponse)
async def update_student(student_id: int, student: Student):
    """Update a student"""
    db = SessionLocal()
    try:
        db_student = db.query(StudentDB).filter(StudentDB.id == student_id).first()
        if not db_student:
            raise HTTPException(status_code=404, detail="Student not found")
        
        # Check if email is being changed and if it already exists
        if student.email != db_student.email:
            existing_student = db.query(StudentDB).filter(StudentDB.email == student.email).first()
            if existing_student:
                raise HTTPException(status_code=400, detail="Email already exists")
        
        db_student.name = student.name
        db_student.email = student.email
        db_student.age = student.age
        db_student.course = student.course
        db_student.phone = student.phone
        
        db.commit()
        db.refresh(db_student)
        return db_student
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()

@app.delete("/api/students/{student_id}")
async def delete_student(student_id: int):
    """Delete a student"""
    db = SessionLocal()
    try:
        db_student = db.query(StudentDB).filter(StudentDB.id == student_id).first()
        if not db_student:
            raise HTTPException(status_code=404, detail="Student not found")
        
        db.delete(db_student)
        db.commit()
        return {"message": "Student deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
