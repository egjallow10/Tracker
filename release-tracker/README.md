#Release Tracker
##Project Layout

Quickstart

Install Python 3.14 and dependencies with uv:

uv python install 3.14
uv python pin 3.14
uv add "fastapi[standard]"
uv add --dev pytest ruff mypy


Run the development server and inspect OpenAPI docs at http://127.0.0.1:8000/docs:

uv run fastapi dev src/release_tracker/main.py


Run tests and quality checks:

uv run pytest
uv run ruff check .
uv run mypy src
