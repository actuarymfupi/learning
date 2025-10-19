# syntax=docker/dockerfile:1
FROM python:3.12-slim

# Install ffmpeg and runtime dependencies
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        ffmpeg \
        curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python dependencies
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Environment and non-root user
ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    DOWNLOADS_DIR=/data/downloads \
    REDIS_URL=redis://redis:6379/0

RUN groupadd -r app && useradd --no-log-init -r -g app app \
    && mkdir -p /data/downloads \
    && chown -R app:app /data /app

USER app

EXPOSE 8000

# Default command runs the API
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
