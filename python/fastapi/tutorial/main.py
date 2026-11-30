from fastapi import FastAPI

from .routers import path_parameters

app = FastAPI()

app.include_router(path_parameters.router)


@app.get("/")
async def root():
    return {"message": "Hello World!"}
