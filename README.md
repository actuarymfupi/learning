# Personal Site + FastAPI Backend

This repository contains a static personal portfolio site (HTML/CSS/JS) and a minimal FastAPI backend scaffolded alongside it.

- Static site: `index.html`, `androidapps.htm`, assets in `css/`, `js/`, `images/`
- Backend: FastAPI app under `backend/` with health check and configuration via environment variables

The existing HTML files are untouched.

## Backend (FastAPI)

A small, production-friendly scaffold is provided:

```
backend/
  ├─ api/
  │   └─ routes.py           # /health endpoint router
  ├─ app/
  │   └─ factory.py          # FastAPI application factory
  ├─ core/
  │   ├─ config.py           # Pydantic settings (env/.env)
  │   └─ logging.py          # Logging configuration
  ├─ models/
  │   └─ schemas.py          # Pydantic models/schemas
  └─ main.py                 # Uvicorn entrypoint (module:app)
```

### Requirements
- Python 3.10+

### Quickstart (no Docker)

1) Create a virtual environment and install dependencies

```
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
```

2) Configure environment (optional – sensible defaults are provided)

```
cp .env.sample .env
# edit .env if needed
```

3) Run the backend with Uvicorn

```
uvicorn backend.main:app --reload
```

4) Verify the health endpoint

```
curl http://127.0.0.1:8000/health
# {"status":"ok","app":"Portfolio Backend","version":"0.1.0","environment":"development"}
```

You can also run via Python directly:

```
python -m backend.main
```

### Configuration
Settings are defined in `backend/core/config.py` using `pydantic-settings`. Default values are provided and can be overridden via environment variables or a local `.env` file (see `.env.sample`). Key variables include:

- `APP_NAME`, `APP_VERSION`
- `ENVIRONMENT`, `DEBUG`, `LOG_LEVEL`
- `HOST`, `PORT`, `RELOAD`

### Notes
- Logging is configured to work with both application and Uvicorn loggers.
- The backend is intentionally minimal and can be expanded with additional routers, dependencies, and database integrations as needed.
