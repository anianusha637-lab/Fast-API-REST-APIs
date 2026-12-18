# Product CRUD REST API: Mini Capstone

## Goal
Build a FastAPI product service with CRUD endpoints, Pydantic input validation, and automated tests.

## Setup
Requires Python 3.10+.
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```
Open http://127.0.0.1:8000/docs to try the endpoints interactively.

## API routes
| Method | Path | Purpose | Success |
|---|---|---|---|
| POST | /products | Create | 201 |
| GET | /products | List | 200 |
| GET | /products/{product_id} | Read one | 200 |
| PUT | /products/{product_id} | Replace | 200 |
| DELETE | /products/{product_id} | Delete | 204 |

## Example JSON
```json
{"name":"Keyboard","price":999.5,"quantity":10,"category":"Electronics"}
```

## Validation
- `name`: 2 to 100 characters, trimmed
- `price`: number greater than 0
- `quantity`: integer 0 or higher
- `category`: 2 to 50 characters, trimmed
- Extra fields forbidden; missing required fields rejected.
- Invalid payloads return HTTP 422; missing products return HTTP 404.

## Automated verification
```bash
python -m pytest -v
```

## How it works
1. FastAPI matches a request to a route.
2. Pydantic checks JSON types and field constraints before the handler runs.
3. POST assigns an incrementing ID and stores the product in a dictionary.
4. GET reads the dictionary; PUT replaces a full product; DELETE removes it.
5. FastAPI returns JSON and the corresponding HTTP status code.

## Important limitation
Data is stored only in memory: restarting the server removes products. The ID counter and dictionary are not safe for concurrent production writes. For production, use PostgreSQL/SQLite with SQLAlchemy, migrations, and appropriate authentication.
