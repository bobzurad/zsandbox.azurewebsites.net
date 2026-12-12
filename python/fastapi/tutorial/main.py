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
from .routers import main_example

app = FastAPI()

app.include_router(main_example.router)  # main summary of examples
app.include_router(response_model.router)  # good stuff here
app.include_router(cookie_parameters.router)
app.include_router(data_types.router)  # good stuff here
app.include_router(example_data.router)
app.include_router(model_validation.router)
app.include_router(request_body.router)  # good stuff here
app.include_router(query_parameters_filter_model.router)
app.include_router(query_parameters.router)
app.include_router(path_parameters.router)


@app.get("/")
async def root():
    return {"message": "Hello World!"}
