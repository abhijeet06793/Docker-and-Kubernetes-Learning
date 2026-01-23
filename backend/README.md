# Backend - Student Management API

FastAPI backend for the Student Management System with PostgreSQL database.

## Prerequisites

- Python 3.11+
- PostgreSQL 15+ (for local development)

## Installation

```bash
pip install -r requirements.txt
```

## Database Setup

### For Local Development

1. Install PostgreSQL if not already installed
2. Create a database:
```bash
createdb studentdb
```

3. Set environment variable (or create a `.env` file):
```bash
export DATABASE_URL=postgresql://postgres:postgres@localhost:5432/studentdb
```

On Windows (PowerShell):
```powershell
$env:DATABASE_URL="postgresql://postgres:postgres@localhost:5432/studentdb"
```

## Running the Backend

### Option 1: Direct Python
```bash
python main.py
```

Or using uvicorn:
```bash
uvicorn main:app --reload
```

The API will be available at: http://localhost:8000

API Documentation: http://localhost:8000/docs

### Option 2: Docker
```bash
docker build -t student-backend .
docker run -p 8000:8000 -e DATABASE_URL=postgresql://postgres:postgres@postgres:5432/studentdb student-backend
```

## Environment Variables

- `DATABASE_URL` - PostgreSQL connection string (default: `postgresql://postgres:postgres@localhost:5432/studentdb`)

## API Endpoints

- `GET /` - Root endpoint
- `POST /api/students` - Create a new student
- `GET /api/students` - Get all students
- `GET /api/students/{student_id}` - Get a specific student
- `PUT /api/students/{student_id}` - Update a student
- `DELETE /api/students/{student_id}` - Delete a student

## Database Schema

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
