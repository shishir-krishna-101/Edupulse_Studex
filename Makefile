
IMAGE_NAME = edupulse-api
IMAGE_TAG = 1.2.1

.PHONY: install run test migrate docker-build docker-run

install:
	python -m pip install -r requirements-dev.txt

run:
	python -m uvicorn main:app --reload

test:
	python -m pytest -q

migrate:
	alembic upgrade head

docker-build:
	docker build -t $(IMAGE_NAME):$(IMAGE_TAG) .

docker-run:
	docker run -d --name edupulse-api-$(IMAGE_TAG) --env-file .env.docker -p 8000:8000 $(IMAGE_NAME):$(IMAGE_TAG)
