# Enterprise AI Assistant Backend

Initial backend scaffold for Enterprise AI Assistant. The application uses FastAPI and a modular monolith structure. Only a health endpoint is implemented in this phase.

## Run locally

Python 3.13 is required. The existing `requirements.txt` is the dependency source for this scaffold.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --reload-dir app
```

Open `http://127.0.0.1:8000/docs` for Swagger UI or `http://127.0.0.1:8000/openapi.json` for the OpenAPI schema. `GET /api/v1/health` returns `{"status":"ok"}`. No database, cache, LLM, or cloud service is needed to run the application.

To override the application title or environment label, copy `.env.example` to `.env` and edit `APP_NAME` or `APP_ENVIRONMENT`. Never commit `.env`.

## Architecture

`app/main.py` creates the FastAPI application. `app/api/v1/router.py` registers the versioned routes. `app/core/` holds shared configuration. `app/modules/` reserves boundaries for auth, users, documents, RAG, chat, agents, audit, and monitoring. `app/infrastructure/` is for shared adapters; `app/workers/` is reserved for background workers. Empty directories are placeholders, not implemented features.

When a complex module needs them, use `domain/` for business rules and contracts, `application/` for use cases, `infrastructure/` for module-specific adapters, and `presentation/` for HTTP endpoints and schemas. Simpler modules need only the layers that provide value. See [ADR 0001](docs/decisions/0001-modular-monolith.md) for the architectural decision.

`migrations/`, `scripts/`, `tests/`, and `docs/` are reserved for future work. No database migrations, CI pipeline, authentication, document processing, RAG, or AI agents are implemented yet.

## Verify

```bash
source .venv/bin/activate
python -m unittest discover -s tests/integration -p 'test_*.py'
```

The checks use the installed FastAPI and HTTPX packages; they do not require an additional test dependency.

## Development tools

Install development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Run quality checks:

```bash
python -m ruff check app tests
python -m ruff format --check app tests
python -m mypy app tests
```
