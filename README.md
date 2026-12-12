# Edupulse_Studex

A Student Management REST API built using Python, FastAPI, PostgreSQL and SQLAlchemy. This project is developed as part of the One2N SRE Bootcamp.

## Features

- Create, retrieve, update and delete student records.
- Healthcheck endpoint.
- Database schema migrations using Alembic.
- API documentation using OpenAPI and Swagger UI.
- Automated tests using Pytest.
- Docker-based application deployment.
- Multi-stage Docker build.
- Runtime environment variable injection.

## Technology Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Pytest
- Docker
- GNU Make

## Local Development Setup

### 1. Clone the repository

```bash
git clone https://github.com/shishir-krishna-101/Edupulse_Studex.git
cd Edupulse_Studex
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### 3. Install development dependencies

```powershell
python -m pip install -r requirements-dev.txt
```

### 4. Configure local environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/student_management
```

Replace `YOUR_PASSWORD` with your local PostgreSQL password.

Ensure PostgreSQL is running and the `student_management` database exists.

Do not commit `.env` or expose database credentials.

### 5. Apply database migrations

```powershell
alembic upgrade head
```

### 6. Start the API locally

```powershell
python -m uvicorn main:app --reload
```

Local API URL: `http://127.0.0.1:8000`

## Docker Deployment

### Prerequisites

- Docker Desktop installed and running.
- PostgreSQL running on the host machine.
- GNU Make installed and available in PATH.
- Database `student_management` created.

### 1. Configure Docker environment variables

Create a file named `.env.docker` in the project root:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@host.docker.internal:5432/student_management
```

Replace `YOUR_PASSWORD` with your PostgreSQL password.

`host.docker.internal` allows the API container to connect to PostgreSQL running on the Windows host.

The `.env.docker` file is supplied to the container at runtime. It is excluded from the Docker build context through `.dockerignore`.

Never commit this file or include actual credentials in documentation.

### 2. Build the Docker image

Using Make:

```powershell
make docker-build
```

This builds the versioned image:

```text
edupulse-api:1.2.1
```

Alternatively, use Docker directly:

```powershell
docker build -t edupulse-api:1.2.1 .
```

### 3. Run the Docker container

Using Make:

```powershell
make docker-run
```

Alternatively, use Docker directly:

```powershell
docker run -d --name edupulse-api-1.2.1 --env-file .env.docker -p 8000:8000 edupulse-api:1.2.1
```

### 4. Verify the running container

```powershell
docker ps
```

Check container logs:

```powershell
docker logs edupulse-api-1.2.1
```

### 5. Access the API

- API base URL: `http://localhost:8000`
- Swagger UI: `http://localhost:8000/docs`
- OpenAPI JSON: `http://localhost:8000/openapi.json`
- Healthcheck: `http://localhost:8000/healthcheck`

### 6. Stop and remove the container

```powershell
docker stop edupulse-api-1.2.1
docker rm edupulse-api-1.2.1
```

## Makefile Commands

| Command | Description |
|---|---|
| `make install` | Install development dependencies |
| `make run` | Start the local development server |
| `make test` | Execute automated tests |
| `make migrate` | Apply database migrations |
| `make docker-build` | Build the versioned Docker image |
| `make docker-run` | Start the Docker container |

## API Documentation

- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI JSON: `http://127.0.0.1:8000/openapi.json`

## Healthcheck

`GET /healthcheck`

## Student API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/students` | Create student |
| GET | `/api/v1/students` | Retrieve all students |
| GET | `/api/v1/students/{student_id}` | Retrieve student |
| PUT | `/api/v1/students/{student_id}` | Replace student |
| PATCH | `/api/v1/students/{student_id}` | Partially update student |
| DELETE | `/api/v1/students/{student_id}` | Delete student |

## Run Tests

Install development dependencies:

```powershell
python -m pip install -r requirements-dev.txt
```

Run tests:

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

## Docker Image Optimization

The Dockerfile uses a multi-stage build:

- Builder stage installs application dependencies.
- Runtime stage uses a clean Python slim image.
- Only the installed dependencies and application source are copied into the runtime stage.

The `.dockerignore` file excludes development environments, Git metadata, Python caches and environment files from the build context.

The production requirements are maintained separately from development/testing dependencies.

## License

This project is for learning and demonstration as part of the One2N SRE Bootcamp.