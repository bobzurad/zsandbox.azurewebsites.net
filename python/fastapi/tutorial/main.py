from fastapi import FastAPI

from .routers import path_parameters
from .routers import query_parameters
from .routers import query_parameters_filter_model
from .routers import request_body
from .routers import model_validation
from .routers import example_data
from .routers import data_types
from .routers import cookie_parameters
from .routers import response_model

app = FastAPI()

app.include_router(response_model.router)
app.include_router(cookie_parameters.router)
app.include_router(data_types.router)
app.include_router(example_data.router)
app.include_router(model_validation.router)
app.include_router(request_body.router)
app.include_router(query_parameters_filter_model.router)
app.include_router(query_parameters.router)
app.include_router(path_parameters.router)


@app.get("/")
async def root():
    return {"message": "Hello World!"}
