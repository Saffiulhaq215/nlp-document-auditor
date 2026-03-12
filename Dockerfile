# 1. Base image for Python 3.12
FROM python:3.12-slim

# 2. Install 'uv' for fast dependency management
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# 3. Set the working directory
WORKDIR /app

# 4. Copy environment files first for caching
COPY pyproject.toml uv.lock ./

# 5. Install dependencies (including the spaCy model)
RUN uv sync --frozen --no-install-project

# 6. Copy the source code
COPY src/ ./src/

# 7. Expose the FastAPI port
EXPOSE 8000

# 8. Start the application
CMD ["uv", "run", "uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]