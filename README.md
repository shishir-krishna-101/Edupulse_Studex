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
- Docker Compose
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
DATABASE_URL=postgresql+psycopg://student_api:YOUR_PASSWORD@localhost:5432/Edupulse_Studex
```

Replace `YOUR_PASSWORD` with your `student_api` password.

Ensure PostgreSQL is running and the `Edupulse_Studex` database exists.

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

## One-Click Local Development Setup

This setup uses Docker Compose and GNU Make to start the REST API and its dependent PostgreSQL service through a repeatable workflow.

### Prerequisites

Install the following tools:

- Docker Desktop
- Docker Compose (included with modern Docker Desktop installations)
- GNU Make

Verify the installations:

```powershell
docker --version
docker compose version
make --version
```

Ensure Docker Desktop is running before executing Make targets.

### 1. Configure environment variables

Create a `.env` file in the project root:

```env
DB_PASSWORD=YOUR_DATABASE_PASSWORD
```

Replace the placeholder with a local development password.

Do not commit `.env` or expose actual credentials.

The Compose configuration uses this variable to configure PostgreSQL and construct the API database connection string.

### 2. Start the application

Run:

```powershell
make up
```

This performs the following operations:

1. Starts PostgreSQL using Docker Compose.
2. Builds the API image.
3. Executes Alembic database migrations.
4. Starts the API using Docker Compose.

PostgreSQL readiness is checked through the Compose healthcheck before dependent API operations proceed.

### 3. Verify the application

API base URL:

`http://localhost:8000`

Swagger UI:

`http://localhost:8000/docs`

OpenAPI JSON:

`http://localhost:8000/openapi.json`

Healthcheck:

`http://localhost:8000/healthcheck`

### 4. Available Make targets

| Target | Description |
|---|---|
| `make install` | Install development dependencies |
| `make run` | Start the API locally |
| `make test` | Run Pytest |
| `make db-start` | Start PostgreSQL through Compose |
| `make docker-build` | Build the API Docker image |
| `make migrate` | Apply Alembic migrations |
| `make docker-run` | Start the API through Compose |
| `make up` | Start the complete environment |
| `make status` | Display Compose service status |
| `make logs` | Follow Compose service logs |
| `make down` | Stop and remove Compose containers and network |

### 5. Inspect services and logs

Check service status:

```powershell
make status
```

View logs:

```powershell
make logs
```

View individual service logs:

```powershell
docker compose logs api
docker compose logs db
```

### 6. Stop the environment

```powershell
make down
```

This stops and removes the Compose containers and network.

The named PostgreSQL volume is retained, so database data persists.

Do not use `docker compose down -v` unless you intentionally want to delete the persistent database volume.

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