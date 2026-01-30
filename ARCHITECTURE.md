# Student Management System - Architecture Documentation

## Overview

The Student Management System is a full-stack web application built with a microservices architecture using Docker containers. The system allows users to manage student information (CRUD operations) through an interactive web interface.

## Architecture Diagram

![Architecture Diagram](Architecture.png)

## System Components

### 1. Frontend Service (Streamlit)
- **Technology**: Streamlit (Python web framework)
- **Port**: 8501
- **Container**: `student-frontend`
- **Responsibilities**:
  - Provides interactive web UI for users
  - Displays student data in tables and cards
  - Handles user input for adding/editing students
  - Shows real-time statistics (total students, average age, courses)
  - Communicates with backend via REST API

### 2. Backend Service (FastAPI)
- **Technology**: FastAPI (Python web framework)
- **Port**: 8000
- **Container**: `student-backend`
- **Responsibilities**:
  - Provides RESTful API endpoints
  - Handles business logic
  - Validates data using Pydantic models
  - Manages database connections using SQLAlchemy ORM
  - Implements CRUD operations for students
  - API documentation available at `/docs`

### 3. Database Service (PostgreSQL)
- **Technology**: PostgreSQL 16 (Alpine)
- **Port**: 5432
- **Container**: `student-postgres`
- **Responsibilities**:
  - Stores all student data persistently
  - Manages data integrity and relationships
  - Provides ACID transactions
  - Uses named volume for data persistence

## Data Flow

### 1. User Creates a Student
```
User (Browser) 
  → Streamlit Frontend (Port 8501)
  → POST http://backend:8000/api/students
  → FastAPI Backend validates data
  → SQLAlchemy ORM
  → PostgreSQL Database
  → Response flows back through the chain
```

### 2. User Views Students
```
User (Browser)
  → Streamlit Frontend
  → GET http://backend:8000/api/students
  → FastAPI Backend
  → SQLAlchemy queries database
  → PostgreSQL returns data
  → Backend formats response
  → Frontend displays in UI
```

## Network Architecture

### Docker Network: `student-network`
- **Type**: Bridge network
- **Purpose**: Enables inter-container communication
- **Service Communication**:
  - Frontend → Backend: `http://backend:8000`
  - Backend → Database: `postgresql://postgres:5432`

### Port Mapping (Host:Container)
- PostgreSQL: `5432:5432`
- Backend API: `8000:8000`
- Frontend UI: `8501:8501`

## Data Persistence

### Volume: `postgres_data`
- **Type**: Named Docker volume
- **Mount Point**: `/var/lib/postgresql/data`
- **Purpose**: Persists PostgreSQL data across container restarts
- **Data Stored**: All student records, indexes, and database metadata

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

### Table: `students`
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | SERIAL | PRIMARY KEY | Auto-incrementing unique identifier |
| name | VARCHAR | NOT NULL | Student's full name |
| email | VARCHAR | UNIQUE, NOT NULL | Student's email address |
| age | INTEGER | NOT NULL | Student's age |
| course | VARCHAR | NOT NULL | Enrolled course name |
| phone | VARCHAR | NULL | Optional phone number |

## API Endpoints

### Base URL: `http://localhost:8000`

| Method | Endpoint | Description | Request Body | Response |
|--------|----------|-------------|--------------|----------|
| GET | `/` | Health check | - | `{"message": "Student Management API", "status": "running"}` |
| POST | `/api/students` | Create student | Student object | Created student with ID |
| GET | `/api/students` | Get all students | - | Array of students |
| GET | `/api/students/{id}` | Get student by ID | - | Single student object |
| PUT | `/api/students/{id}` | Update student | Student object | Updated student |
| DELETE | `/api/students/{id}` | Delete student | - | Success message |

### Student Object Schema
```json
{
  "name": "string",
  "email": "string",
  "age": integer,
  "course": "string",
  "phone": "string (optional)"
}
```

## Environment Variables

### PostgreSQL Service
- `POSTGRES_USER`: Database username
- `POSTGRES_PASSWORD`: Database password
- `POSTGRES_DB`: Database name

### Backend Service
- `DATABASE_URL`: Full PostgreSQL connection string
- `DB_HOST`: Database hostname
- `DB_USER`: Database user
- `DB_PASSWORD`: Database password
- `DB_NAME`: Database name
- `PYTHONUNBUFFERED`: Python output buffering setting

### Frontend Service
- `API_URL`: Backend API endpoint URL

## Service Dependencies

### Startup Order
1. **PostgreSQL** starts first
2. **Health Check** runs (PostgreSQL must be ready)
3. **Backend** starts after PostgreSQL is healthy
4. **Frontend** starts after Backend is running

### Health Check Configuration
```yaml
healthcheck:
  test: ["CMD-SHELL", "pg_isready -U postgres"]
  interval: 5s
  timeout: 5s
  retries: 5
```

## Technology Stack

### Frontend
- **Streamlit**: 1.31.0 - Web framework
- **Requests**: 2.31.0 - HTTP client
- **Pandas**: 2.2.0 - Data manipulation

### Backend
- **FastAPI**: 0.109.0 - Web framework
- **Uvicorn**: 0.27.0 - ASGI server
- **Pydantic**: 2.5.3 - Data validation
- **SQLAlchemy**: 2.0.25 - ORM
- **psycopg2-binary**: 2.9.9 - PostgreSQL adapter

### Database
- **PostgreSQL**: 16-alpine - Relational database

### Infrastructure
- **Docker**: Containerization platform
- **Docker Compose**: Multi-container orchestration

## Security Considerations

### Current Setup (Development)
- Default PostgreSQL credentials (should be changed for production)
- No SSL/TLS encryption
- No authentication/authorization on API
- CORS enabled for all origins

### Production Recommendations
- Use strong, unique passwords
- Implement SSL/TLS for all connections
- Add authentication (JWT tokens, OAuth2)
- Restrict CORS to specific origins
- Use secrets management (Docker secrets, Vault)
- Implement rate limiting
- Add input sanitization
- Regular security audits

## Deployment

### Local Development
```bash
docker-compose up --build
```

### Production Considerations
- Use environment-specific configurations
- Implement CI/CD pipelines
- Add monitoring and logging (Prometheus, Grafana)
- Set up backups for PostgreSQL
- Use reverse proxy (Nginx, Traefik)
- Implement load balancing for high availability

## Monitoring & Logging

### Logs Access
```bash
# View all logs
docker-compose logs

# Follow specific service logs
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f postgres
```

### Health Monitoring
- PostgreSQL: Built-in health check (`pg_isready`)
- Backend: `/` endpoint for basic health check
- Frontend: Streamlit health status

## Scalability

### Current Limitations
- Single instance of each service
- No load balancing
- No caching layer

### Scaling Options
- Horizontal scaling: Multiple backend/frontend instances
- Add Redis for caching
- Implement database read replicas
- Use container orchestration (Kubernetes)
- Add message queue for async operations (RabbitMQ, Kafka)

## Backup & Recovery

### Database Backup
```bash
# Backup
docker exec student-postgres pg_dump -U postgres studentdb > backup.sql

# Restore
docker exec -i student-postgres psql -U postgres studentdb < backup.sql
```

### Volume Backup
```bash
docker run --rm -v postgres_data:/data -v $(pwd):/backup alpine tar czf /backup/postgres_backup.tar.gz /data
```

## Troubleshooting

### Common Issues

**Backend can't connect to database:**
- Check if PostgreSQL is healthy: `docker ps`
- Verify `DATABASE_URL` environment variable
- Check network connectivity: `docker network inspect student-network`

**Frontend can't reach backend:**
- Verify `API_URL` environment variable
- Check if backend is running: `curl http://localhost:8000`
- Inspect backend logs: `docker-compose logs backend`

**Data not persisting:**
- Check volume exists: `docker volume ls`
- Verify volume mount in docker-compose.yml

## Maintenance

### Updating Dependencies
```bash
# Update backend dependencies
cd backend
pip install --upgrade -r requirements.txt
pip freeze > requirements.txt

# Update frontend dependencies
cd frontend
pip install --upgrade -r requirements.txt
pip freeze > requirements.txt
```

### Database Migrations
Currently, SQLAlchemy creates tables automatically. For complex schema changes:
1. Use Alembic for migrations
2. Version control your schema
3. Test migrations in staging first

## Contact & Support

For issues or questions, refer to:
- Backend API docs: http://localhost:8000/docs
- Project README.md
- Individual service README files in `backend/` and `frontend/`
