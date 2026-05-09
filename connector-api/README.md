# Connector API (FastAPI)

This backend app implements connector configuration endpoints (test, verify & save, update). For local development we recommend using Python 3.11.

Quick start (Windows)

1. Create a venv with Python 3.11 (recommended):

   ```cmd
   cd /d E:\Connectors\connector-api
   py -3.11 -m venv .venv
   .venv\Scripts\activate
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

   If you prefer, run the helper script `scripts\create_venv_windows.bat` which will attempt to create a venv using Python 3.11 and fall back to `python`.

2. Copy `.env.example` to `.env` and configure `DATABASE_URL` / `ALLOWED_ORIGINS` as needed.

3. Start the server:

   ```cmd
   python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
   ```

4. Health check:

   ```cmd
   curl http://127.0.0.1:8000/health
   # expected response: {"status": "ok"}
   ```

Notes:
- For local development we configured `requirements.txt` to use `aiosqlite` to avoid building `asyncpg` native extensions on Windows. For production with Postgres, install `asyncpg` and configure `DATABASE_URL` accordingly.
- Use Alembic for production database migrations; the app currently creates tables at startup for convenience in development.
