# FastAPI Tutorial

This is an API written in [python](https://www.python.org/) using [FastAPI](https://fastapi.tiangolo.com/). The code here follows the [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/) and was bootstraped with:

```bash
uv init tutorial --bare
cd tutorial
uv add fastapi[standard]
source .venv/bin/activate
```

## Prerequisites
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

Note: uv will create a virtual python environment and install python if you don't have it

## Running
```
uv run fastapi dev
```

The application is available at http://127.0.0.1:8000

Swagger is available at http://127.0.0.1:8000/docs

Redoc is available at http://127.0.0.1:8000/redoc