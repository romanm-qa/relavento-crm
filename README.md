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
| FastAPI | REST API framework | Installed |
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
```

Expected results:

- Python 3.14.x
- No broken requirements.
- FastAPI version matches `requirements.txt`.

### 6. Configure PyCharm (Optional)

Select the Python interpreter from the project's virtual environment.

- macOS / Linux: `.venv/bin/python`
- Windows: `.venv\Scripts\python.exe`

### 7. Deactivate the Virtual Environment

```bash
deactivate
```

## Dependency Management

Application dependencies are pinned in `requirements.txt`.

The virtual environment is excluded from version control
and should be recreated locally.
