FROM python:3.12-slim AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    UV_LINK_MODE=copy

RUN pip install --no-cache-dir uv==0.5.*

WORKDIR /app

COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

COPY src/ ./src/

EXPOSE 8501

ENV PYTHONPATH=/app/src

CMD ["uv", "run", "--no-sync", "streamlit", "run", "src/pdpl_assistant/app.py", \
     "--server.port=8501", "--server.address=0.0.0.0", "--server.headless=true"]
