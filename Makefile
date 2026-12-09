
.PHONY: install run test migrate

install:
	pip install -r requirements.txt

run:
	uvicorn main:app --reload

test:
	python -m pytest -q

migrate:
	alembic upgrade head
