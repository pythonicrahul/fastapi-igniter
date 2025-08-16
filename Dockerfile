FROM python:3.12-slim

# Install system deps (gdbm for Celery Beat)
RUN apt-get update && apt-get install -y libgdbm-dev && rm -rf /var/lib/apt/lists/*

# Install uv
RUN pip install --no-cache-dir uv

WORKDIR /app

# Ensure uv keeps its venv inside container, not project dir
ENV UV_PROJECT_ENV=/usr/local/.venv

# Copy deps first
COPY pyproject.toml uv.lock* ./
RUN uv sync --frozen --no-dev

# Copy project
COPY . .

EXPOSE 8000

# Default CMD (can be overridden in docker-compose)
CMD ["uv", "run", "gunicorn", "main:app", "--workers", "4", "--worker-class", "uvicorn.workers.UvicornWorker", "--bind", "0.0.0.0:8000"]
