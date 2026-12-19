
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base
from app.dependencies import get_db
from main import app

# Use a separate in-memory SQLite database for tests.
SQLALCHEMY_DATABASE_URL = "sqlite://"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


def override_get_db():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


def test_healthcheck():
    response = client.get("/healthcheck")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_student_crud():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    # Create
    response = client.post(
        "/api/v1/students",
        json={
            "name": "Test Student",
            "email": "test@example.com",
            "age": 22,
        },
    )
    assert response.status_code == 201
    student_id = response.json()["id"]

    # Get all
    response = client.get("/api/v1/students")
    assert response.status_code == 200
    assert len(response.json()) == 1

    # Get by ID
    response = client.get(f"/api/v1/students/{student_id}")
    assert response.status_code == 200

    # Update
    response = client.put(
        f"/api/v1/students/{student_id}",
        json={
            "name": "Updated Student",
            "email": "updated@example.com",
            "age": 23,
        },
    )
    assert response.status_code == 200
    assert response.json()["name"] == "Updated Student"

    # Partial update
    response = client.patch(
        f"/api/v1/students/{student_id}",
        json={"age": 24},
    )
    assert response.status_code == 200
    assert response.json()["age"] == 24

    # Delete
    response = client.delete(f"/api/v1/students/{student_id}")
    assert response.status_code == 200

    # Confirm deletion
    response = client.get(f"/api/v1/students/{student_id}")
    assert response.status_code == 404
