.PHONY: install-backend install-frontend dev-backend dev-frontend lint format test

install-backend:
	python -m venv .venv && .venv/Scripts/activate && pip install -r backend/requirements.txt && python -m spacy download en_core_web_trf

install-frontend:
	cd frontend && pnpm install

dev-backend:
	.venv/Scripts/activate && uvicorn backend.app.main:app --reload --port 8001

dev-frontend:
	cd frontend && pnpm run dev -- --port 5175

lint:
	.venv/Scripts/activate && cd backend && ruff check .

format:
	.venv/Scripts/activate && cd backend && black .

test:
	.venv/Scripts/activate && cd backend && pytest

