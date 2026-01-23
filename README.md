# Student Management System

A full-stack web application to manage student information with FastAPI backend and Streamlit frontend.

## Project Structure

```
Simple_app/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── requirements.txt     # Backend dependencies
│   ├── README.md           # Backend documentation
│   └── students.db         # SQLite database (created on first run)
│
├── frontend/
│   ├── app.py              # Streamlit application
│   ├── requirements.txt    # Frontend dependencies
│   └── README.md          # Frontend documentation
│
└── README.md              # This file
```

## Features

- ✅ Add new students with information (name, email, age, course, phone)
- ✅ View all students in an interactive table
- ✅ Edit existing student information
- ✅ Delete students
- ✅ Real-time statistics (total students, average age, unique courses)
- ✅ **PostgreSQL database** for robust data persistence
- ✅ RESTful API with FastAPI
- ✅ Beautiful Streamlit UI
- ✅ Docker containerization with Docker Compose

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- Docker and Docker Compose (for containerized deployment)
- PostgreSQL 15+ (for local development without Docker)

## Installation & Setup

### 1. Backend Setup

```bash
cd backend
pip install -r requirements.txt
```

### 2. Frontend Setup

```bash
cd frontend
pip install -r requirements.txt
```

## Running the Application

### Option 1: Using Docker Compose (Recommended)

The easiest way to run the entire application:

```bash
docker-compose up --build
```

This will start both backend and frontend automatically:
- Backend: http://localhost:8000
- Frontend: http://localhost:8501
- API Docs: http://localhost:8000/docs

To stop the application:
```bash
docker-compose down
```

### Option 2: Manual Setup

You need to run both backend and frontend in separate terminals.

#### Terminal 1 - Start Backend

```bash
cd backend
python main.py
```

Backend will run at: http://localhost:8000
API Documentation: http://localhost:8000/docs

#### Terminal 2 - Start Frontend

```bash
cd frontend
streamlit run app.py
```

Frontend will open automatically in your browser at: http://localhost:8501

### Option 3: Docker (Individual Containers)

#### Build and run backend:
```bash
cd backend
docker build -t student-backend .
docker run -p 8000:8000 student-backend
```

#### Build and run frontend:
```bash
cd frontend
docker build -t student-frontend .
docker run -p 8501:8501 student-frontend
```

## API Endpoints

- `GET /` - Root endpoint
- `POST /api/students` - Create a new student
- `GET /api/students` - Get all students
- `GET /api/students/{student_id}` - Get a specific student
- `PUT /api/students/{student_id}` - Update a student
- `DELETE /api/students/{student_id}` - Delete a student

## Technology Stack

**Backend:**
- FastAPI - Modern, fast web framework
- **PostgreSQL - Robust relational database**
- **SQLAlchemy - SQL toolkit and ORM**
- **psycopg2 - PostgreSQL adapter**
- Pydantic - Data validation
- Uvicorn - ASGI server

**Frontend:**
- Streamlit - Interactive web app framework
- Requests - HTTP library
- Pandas - Data manipulation

**Infrastructure:**
- Docker - Containerization
- Docker Compose - Multi-container orchestration

## Database

The application uses PostgreSQL database for robust and scalable data persistence. When using Docker Compose, PostgreSQL runs in a separate container with data persisted in a Docker volume.

### Database Schema

```sql
CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    name VARCHAR NOT NULL,
    email VARCHAR UNIQUE NOT NULL,
    age INTEGER NOT NULL,
    course VARCHAR NOT NULL,
    phone VARCHAR
);
```

### Connection Details (Docker Compose)

- **Host:** postgres (container name)
- **Port:** 5432
- **Database:** studentdb
- **User:** postgres
- **Password:** postgres

For local development, update the `DATABASE_URL` environment variable in the backend.

## Screenshots

The application provides:
- Sidebar form for adding/editing students
- Main area with statistics dashboard
- Expandable student cards with action buttons
- Full data table view with pandas DataFrame

Enjoy using the Student Management System! 🎓
