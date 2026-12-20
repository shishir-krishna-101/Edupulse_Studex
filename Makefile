
#IMAGE_NAME = edupulse-api
#IMAGE_TAG = 1.2.1

.PHONY: install run test build lint migrate docker-build docker-run db-start up down status logs

install:
	python -m pip install -r requirements-dev.txt

run:
	python -m uvicorn main:app --reload

test:
	python -m pytest -q

build:
	python -m compileall -q app main.py

lint:
	python -m ruff check .

#Steps before Compose
# migrate:
# 	alembic upgrade head

# docker-build:
# 	docker build -t $(IMAGE_NAME):$(IMAGE_TAG) .

# docker-run:
# 	docker run -d --name edupulse-api-$(IMAGE_TAG) --env-file .env.docker -p 8000:8000 $(IMAGE_NAME):$(IMAGE_TAG)


#Steps with Compose
# Start PostgreSQL through Docker Compose
db-start:
	docker compose up -d db

# Build the API image defined in compose.yaml
docker-build:
	docker compose build api

# Apply Alembic migrations against the Compose database
migrate: db-start docker-build
	docker compose run --rm api alembic upgrade head

# Start the API through Docker Compose
docker-run: db-start migrate
	docker compose up -d api

# Start the complete local development environment
up: docker-run

# Stop services without deleting persistent database data
down:
	docker compose down

# Display Compose service status
status:
	docker compose ps

# Follow service logs
logs:
	docker compose logs -f
