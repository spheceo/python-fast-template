# {{ project_name }}

This repository provides a minimal Python API template built with FastAPI and Uvicorn.

It uses the [Just](https://github.com/casey/just) task runner for local development, but this can be replaced with alternatives.

## Getting Started

First, install dependencies:

```bash
uv sync
```

Then run the development server:

```bash
just dev
```

The `dev` recipe runs:

```bash
uv run uvicorn src.index:app --reload --port 8080
```

`--reload` enables live-reload mode for local development. It watches your project files and automatically restarts the app whenever code changes.

Open [http://localhost:8080](http://localhost:8080) with your browser or API client to see the result.

You can start editing the API by modifying `src/index.py`. The API auto-updates as you edit the file.

## Deploy on Vercel

The recommended way to deploy this FastAPI app is to use the [Vercel Platform](https://vercel.com/new).

Check out the [Vercel FastAPI documentation](https://vercel.com/docs/frameworks/backend/fastapi) for more details.
