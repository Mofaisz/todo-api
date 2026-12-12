# todo-api: FastAPI CRUD service

A small REST API for managing to-dos, built with **FastAPI**, **SQLAlchemy** and **SQLite**, with request and response validation through **Pydantic v2**.

## Endpoints
| Method | Path | Description |
|---|---|---|
| `GET` | `/` | Health / welcome message |
| `POST` | `/todos/` | Create a to-do |
| `GET` | `/todos/` | List all to-dos |
| `GET` | `/todos/{id}` | Get one to-do (404 if missing) |
| `PUT` | `/todos/{id}` | Update a to-do |
| `DELETE` | `/todos/{id}` | Delete a to-do (204) |

Interactive docs are at `/docs` (Swagger UI) once the app is running.

## Run
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

## Test
```bash
pip install pytest httpx
pytest -q
```

## Structure
```
main.py        # app + router wiring
database.py    # SQLAlchemy engine/session (SQLite)
models.py      # Todo table
schemas.py     # Pydantic request/response models
routers/todo.py
tests/test_todos.py
```
