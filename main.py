
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
import logging


# --------------------------------------------------
# 1. Logging configuration
# --------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# --------------------------------------------------
# 2. Create FastAPI application
# --------------------------------------------------

app = FastAPI(
    title="Student Management API",
    description="REST API for managing student records",
    version="1.0.0"
)


# --------------------------------------------------
# 3. Pydantic models
# --------------------------------------------------

class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: str
    age: int = Field(gt=0, le=120)


class StudentPatch(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    email: str | None = None
    age: int | None = Field(default=None, gt=0, le=120)


class StudentResponse(BaseModel):
    id: int
    name: str
    email: str
    age: int


# --------------------------------------------------
# 4. Temporary in-memory storage
# --------------------------------------------------

students = {}

next_student_id = 1


# --------------------------------------------------
# 5. Health check endpoint
# --------------------------------------------------

@app.get("/healthcheck")
def healthcheck():
    return {"status": "healthy"}


# --------------------------------------------------
# 6. Create a student - POST
# --------------------------------------------------

@app.post(
    "/api/v1/students",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_student(student: StudentCreate):

    global next_student_id

    student_id = next_student_id

    new_student = {
        "id": student_id,
        **student.model_dump()
    }

    students[student_id] = new_student

    next_student_id += 1

    logger.info("Created student with ID %s", student_id)

    return new_student


# --------------------------------------------------
# 7. Retrieve all students - GET
# --------------------------------------------------

@app.get(
    "/api/v1/students",
    response_model=list[StudentResponse]
)
def get_all_students():

    logger.info("Retrieving all students")

    return list(students.values())


# --------------------------------------------------
# 8. Retrieve one student - GET
# --------------------------------------------------

@app.get(
    "/api/v1/students/{student_id}",
    response_model=StudentResponse
)
def get_student(student_id: int):

    if student_id not in students:
        logger.warning("Student ID %s not found", student_id)

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    logger.info("Retrieved student with ID %s", student_id)

    return students[student_id]


# --------------------------------------------------
# 9. Replace entire student record - PUT
# --------------------------------------------------

@app.put(
    "/api/v1/students/{student_id}",
    response_model=StudentResponse
)
def update_student(student_id: int, student: StudentCreate):

    if student_id not in students:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    updated_student = {
        "id": student_id,
        **student.model_dump()
    }

    students[student_id] = updated_student

    logger.info("Updated entire student record: %s", student_id)

    return updated_student


# --------------------------------------------------
# 10. Partially update student record - PATCH
# --------------------------------------------------

@app.patch(
    "/api/v1/students/{student_id}",
    response_model=StudentResponse
)
def patch_student(student_id: int, student: StudentPatch):

    if student_id not in students:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    updated_fields = student.model_dump(exclude_unset=True)

    if not updated_fields:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No fields provided for update"
        )

    students[student_id].update(updated_fields)

    logger.info("Partially updated student record: %s", student_id)

    return students[student_id]


# --------------------------------------------------
# 11. Delete student - DELETE
# --------------------------------------------------

@app.delete("/api/v1/students/{student_id}")
def delete_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    del students[student_id]

    logger.info("Deleted student with ID %s", student_id)

    return {"message": "Student deleted successfully"}
