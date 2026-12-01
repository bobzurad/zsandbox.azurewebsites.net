from fastapi import FastAPI

from .routers import path_parameters
from .routers import query_parameters
from .routers import query_parameters_filter_model
from .routers import request_body
from .routers import model_validation

app = FastAPI()

app.include_router(path_parameters.router)
app.include_router(query_parameters.router)
app.include_router(query_parameters_filter_model.router)
app.include_router(request_body.router)
app.include_router(model_validation.router)


@app.get("/")
async def root():
    return {"message": "Hello World!"}
