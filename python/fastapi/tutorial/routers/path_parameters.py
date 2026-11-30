from enum import StrEnum
from fastapi import APIRouter

router = APIRouter()


class ModelName(StrEnum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"


@router.get("/items/{item_id}")
async def read_items(item_id: int):
    return {"item_id": item_id}


# this must come before /items/{user_id} otherwise /items/me will be mistaken for a user with and id of "me"
@router.get("/users/me")
async def read_user_me():
    return {"user_id": "the current user"}


@router.get("/users/{user_id}")
async def read_users(user_id: str):
    return {"user_id": user_id}


@router.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet:
        return {"model_name": model_name, "message": "Deep Learning FTW!"}

    if model_name.value == "lenet":
        return {"model_name": model_name, "message": "LeCNN all the images"}

    return {"model_name": model_name, "message": "Have some residuals"}


# :path denotes that file_path is an actual path to a file
# call with /files//home/johndoe/myfile.txt
@router.get("/files/{file_path:path}")
async def read_file(file_path: str):
    return {"file_path": file_path}
