# Relavento CRM

Relavento CRM is a B2B customer relationship management platform
designed to manage companies, contacts, and business relationships.

The project focuses on backend development, REST API design,
and automated testing.

## Project Status

Under active development.

Current milestone: **v0.1 — Foundation**

## Technology Stack

| Technology | Purpose | Status |
|---|---|---|
| Python 3.14 | Programming language | Configured |
| FastAPI | REST API framework | Configured |
| Uvicorn | ASGI web server | Configured |
| PostgreSQL | Relational database | Planned |
| SQLAlchemy | Object-relational mapping | Planned |
| Alembic | Database migrations | Planned |
| Pytest | Automated testing | Planned |
| GitHub Actions | Continuous integration | Planned |

## Getting Started

### Prerequisites

- Python 3.14
- Git

The development environment has been verified on macOS
with Python 3.14.4 and Zsh.

### 1. Clone the Repository

```bash
git clone https://github.com/romanm-qa/relavento-crm.git
cd relavento-crm
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 3. Activate the Virtual Environment

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Verify the Environment

```bash
python --version
python -m pip check
python -c "import fastapi; print(fastapi.__version__)"
python -m uvicorn --version
```

Expected results:

- Python 3.14.x
- No broken requirements.
- FastAPI and Uvicorn versions match `requirements.txt`.

### 6. Configure PyCharm (Optional)

Select the Python interpreter from the project's virtual environment.

- macOS / Linux: `.venv/bin/python`
- Windows: `.venv\Scripts\python.exe`

### 7. Run the Application

From the repository root, with the virtual environment activated, run:

```bash
python -m uvicorn backend.app.main:app --reload
```

The development server listens on `http://127.0.0.1:8000`.

The `--reload` option automatically restarts the server
when Python source files change.

### 8. Verify the Application

| Resource | URL | Expected Result |
|---|---|---|
| Swagger UI | http://127.0.0.1:8000/docs | Interactive documentation for `GET /health` |
| OpenAPI Schema | http://127.0.0.1:8000/openapi.json | HTTP 200 with the OpenAPI schema describing `GET /health` and its 200 response |
| Health Check | http://127.0.0.1:8000/health | HTTP 200 with `{"status":"ok"}` |

#### Health Check

`GET /health` verifies that the application can respond to HTTP requests.
It requires no authentication, request body, or parameters.
It does not check database connectivity or external services.

With the server running, open the health check URL in a browser
or run this command in a second terminal.

```bash
curl -i http://127.0.0.1:8000/health
```

Expect `200 OK`, a `Content-Type` of `application/json`, and the following body.

```json
{"status":"ok"}
```

The root path (`/`) returns HTTP 404 because no route is registered for it.

### 9. Stop the Application

Press `Ctrl + C` in the terminal running Uvicorn.

Wait for the following message:

```text
Application shutdown complete.
```

### 10. Deactivate the Virtual Environment

```bash
deactivate
```

## Dependency Management

Application dependencies are pinned in `requirements.txt`.

The virtual environment is excluded from version control
and should be recreated locally.
