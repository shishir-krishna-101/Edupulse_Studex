#Python base image
#Install application dependencies
#Prepare dependencies under /install
FROM python:3.15-slim AS builder

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

#Clean Python base image
#Copy installed dependencies
#Copy application source code
#Start Uvicorn
FROM python:3.15-slim AS runtime

WORKDIR /app

COPY --from=builder /install/ /usr/local/
COPY . .

# This port will be used by the FastAPI application
EXPOSE 8000

# Start FastAPI inside the container
CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]