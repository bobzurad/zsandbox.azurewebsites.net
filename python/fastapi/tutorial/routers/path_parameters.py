from enum import StrEnum
from typing import Annotated
from fastapi import APIRouter, Path, Query

router = APIRouter()


class ModelName(StrEnum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"


@router.get("/path/items/{item_id}")
async def read_items(
    # ge=1 validates that item_id will be greater than or equal to 1
    # also available is gt (greater than), lt (less than), and le (less than or equal to)
    item_id: Annotated[int, Path(title="The ID of the item to get", ge=1)],
    size: Annotated[float, Query(gt=0, lt=10.5)],
    q: Annotated[str | None, Query(alias="item-query")] = None,
):
    results = {"item_id": item_id}
    if size:
        results.update({"size": size})
    if q:
        results.update({"q": q})
    return results


# this must come before /items/{user_id} otherwise /items/me will be mistaken for a user with and id of "me"
@router.get("/path/users/me")
async def read_user_me():
    return {"user_id": "the current user"}


@router.get("/path/users/{user_id}")
async def read_users(user_id: str):
    return {"user_id": user_id}


@router.get("/path/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet:
        return {"model_name": model_name, "message": "Deep Learning FTW!"}

    if model_name.value == "lenet":
        return {"model_name": model_name, "message": "LeCNN all the images"}

    return {"model_name": model_name, "message": "Have some residuals"}


# :path denotes that file_path is an actual path to a file
# call with /files//home/johndoe/myfile.txt
@router.get("/path/files/{file_path:path}")
async def read_file(file_path: str):
    return {"file_path": file_path}
