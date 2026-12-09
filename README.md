# Student Management API

A REST API built using Python, FastAPI, PostgreSQL and SQLAlchemy to manage student records.

## Features

- Create a student
- Retrieve all students
- Retrieve a student by ID
- Update a student
- Partially update a student
- Delete a student
- Healthcheck endpoint
- Database schema migrations using Alembic
- API documentation using OpenAPI
- Automated tests using Pytest

## Technology Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Pytest

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/shishir-krishna-101/student-management-api.git
cd student-management-api
```

### 2. Create and activate virtual environment

Windows PowerShell:

# Create virtual environment
```powershell
python -m venv .venv
```

# Allow activation scripts for this PowerShell session only
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

# Activate virtual environment
```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/student_management
```

Replace `YOUR_PASSWORD` with your local PostgreSQL password.

Ensure the `student_management` database exists.

### 5. Apply database migrations

```powershell
alembic upgrade head
```

### 6. Start the API

```powershell
uvicorn main:app --reload
```

API base URL: `http://127.0.0.1:8000`

## API Documentation

- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI JSON: `http://127.0.0.1:8000/openapi.json`

## Healthcheck

`GET /healthcheck`

## Student Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/students` | Create student |
| GET | `/api/v1/students` | Retrieve all students |
| GET | `/api/v1/students/{student_id}` | Retrieve student |
| PUT | `/api/v1/students/{student_id}` | Replace student |
| PATCH | `/api/v1/students/{student_id}` | Partially update student |
| DELETE | `/api/v1/students/{student_id}` | Delete student |

## Run Tests

```powershell
python -m pytest -q
```

## Database Migrations

Create a migration:

```powershell
alembic revision --autogenerate -m "describe_schema_change"
```

Apply migrations:

```powershell
alembic upgrade head
```

## License

This project is for learning and demonstration as part of the One2N SRE Bootcamp.