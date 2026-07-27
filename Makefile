.PHONY: install lint format test check run-backend run-frontend docker-up docker-down

install:
	pip install -r requirements.txt

lint:
	ruff check .

format:
	ruff check . --fix
	ruff format .

test:
	pytest

check:
	pre-commit run --all-files

run-backend:
	cd backend && uvicorn app.main:app --reload

run-frontend:
	cd frontend && npm start

docker-up:
	docker compose up -d

docker-down:
	docker compose down