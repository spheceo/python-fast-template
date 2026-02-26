# Prevent Python from writing .pyc files
export PYTHONDONTWRITEBYTECODE := "1"

# Install dependencies
sync:
    @uv sync

# Run the development server
dev:
    @uv run uvicorn src.index:app --reload --port 8080
