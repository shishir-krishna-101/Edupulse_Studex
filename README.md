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

## Continuous Integration – GitHub Actions

This project uses GitHub Actions to automate application validation and Docker image publication.

Two workflows are maintained to demonstrate different approaches to implementing CI:

1. **Edupulse CI – Direct Commands**
2. **Edupulse CI – Make Commands**

### CI Architecture

The Make-based workflow executes the following stages on a GitHub self-hosted runner:

1. Checkout the repository.
2. Verify Python and GNU Make.
3. Create a Python virtual environment.
4. Install development dependencies using `make install`.
5. Build and validate the API using `make build`.
6. Execute tests using `make test`.
7. Perform code linting using `make lint`.
8. Authenticate with Docker Hub.
9. Build the Docker image using the existing Dockerfile.
10. Push the image to Docker Hub.

Docker image publication occurs only after the build, test and lint stages succeed.

### GitHub Actions Workflows

Workflow files are maintained under:

`.github/workflows/`

| Workflow | Purpose | Execution |
|---|---|---|
| `ci-original.yml` | Demonstrates CI using direct Python commands | Manual |
| `ci-make.yml` | Uses Make targets and publishes the Docker image | Automatic push trigger and manual |

### Automatic and Manual Triggers

The Make-based workflow supports:

- Automatic execution when relevant application or build-related files change.
- Manual execution through GitHub Actions using `workflow_dispatch`.

The automatic trigger is restricted using branch and path filters.

Configured branches:

- `main`
- `milestone4-ci-pipeline`

Configured paths:

- `app/**`
- `tests/**`
- `alembic/**`
- `main.py`
- `alembic.ini`
- `Dockerfile`
- `.dockerignore`
- `compose.yaml`
- `requirements.txt`
- `requirements-dev.txt`
- `Makefile`
- `pyproject.toml`
- `.github/workflows/ci-make.yml`

Documentation-only changes, such as changes to `README.md`, are intentionally excluded from the Make workflow's automatic push trigger.

### Self-Hosted GitHub Actions Runner

The CI pipeline uses a self-hosted GitHub Actions runner configured on the local development machine.

Runner labels:

- `self-hosted`
- `Linux`
- `X64`

The runner executes workflow jobs locally and requires the machine and runner process to be available when a workflow is scheduled.

The workflow uses the runner's Python environment, GNU Make and Docker installation.

### CI Environment and Tests

Development dependencies are installed using:

```bash
make install
```

The CI workflow configures:

```bash
DATABASE_URL=sqlite://
```

The tests use an in-memory SQLite database through a FastAPI dependency override. This keeps CI tests independent of the application's PostgreSQL database.

The application continues to use PostgreSQL for its normal runtime environment.

### Docker Hub Image Publication

The Make-based workflow publishes the application image to Docker Hub.

Repository:

`shishirkrishna/edupulse-api`

Images are tagged using the full Git commit SHA:

```text
shishirkrishna/edupulse-api:<commit-sha>
```

Example:

```bash
docker pull shishirkrishna/edupulse-api:<commit-sha>
```

Using commit SHA tags makes it possible to identify the source commit associated with a published image.

The workflow authenticates using GitHub repository secrets:

| Secret | Purpose |
|---|---|
| `DOCKERHUB_USERNAME` | Docker Hub username |
| `DOCKERHUB_TOKEN` | Docker Hub access token |

Credentials must be configured in GitHub repository settings and must never be committed to source code or printed in workflow logs.

### Inspecting CI Runs

To inspect workflow executions:

1. Open the repository on GitHub.
2. Navigate to **Actions**.
3. Select the required workflow.
4. Open a workflow run.
5. Inspect individual job steps and logs.

A successful Make-based CI run confirms that the application validation and Docker image publication stages completed successfully.

### Troubleshooting

| Problem | Things to inspect |
|---|---|
| Workflow does not trigger | Branch and path filters |
| Runner does not pick up a job | Runner availability and labels |
| Dependency installation fails | Python version and package installation logs |
| Tests fail | Test output and `DATABASE_URL` configuration |
| Linting fails | Ruff output and `pyproject.toml` |
| Docker login fails | GitHub repository secrets |
| Docker build fails | Dockerfile and build context |
| Docker push fails | Docker Hub credentials and repository permissions |

### Security Considerations

- Registry credentials are stored as GitHub repository secrets.
- Workflow token permissions are restricted to the required access.
- The self-hosted runner should only execute trusted repository workflows.
- Environment files and credentials are excluded from the Docker build context.
- SHA-based image tags provide traceability between source commits and published images.


## License

This project is for learning and demonstration as part of the One2N SRE Bootcamp.