# Frontend - Streamlit Application

Streamlit frontend for the Student Management System.

## Installation

```bash
pip install -r requirements.txt
```

## Running the Frontend

Make sure the backend is running first at http://localhost:8000

### Option 1: Direct Python
```bash
streamlit run app.py
```

The application will open in your browser at: http://localhost:8501

### Option 2: Docker
```bash
docker build -t student-frontend .
docker run -p 8501:8501 -e API_URL=http://backend:8000/api student-frontend
```

## Features

- Add new students
- View all students with statistics
- Edit existing students
- Delete students
- Beautiful, interactive UI with real-time updates
- Data visualization with pandas DataFrames
