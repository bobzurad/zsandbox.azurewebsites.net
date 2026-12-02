from typing import Annotated

from fastapi import APIRouter, Body
from pydantic import BaseModel


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


router = APIRouter()


@router.post("/body/items/")
async def create_item(item: Item):
    item_dict = item.model_dump()
    if item.tax is not None:
        price_with_tax = item.price + item.tax
        item_dict.update({"price_with_tax": price_with_tax})
    return item_dict


@router.put("/body/items/{item_id}")
async def update_item(
    item_id: int,  # path parameter take from the path
    item: Item,  # pydantic model taken from the body
    q: str | None = None,  # query parameter taken from the query string
):
    result = {"item_id": item_id, **item.model_dump()}
    if q:
        result.update({"q": q})
    return result


class User(BaseModel):
    username: str
    full_name: str | None = None


# multiple request body models
@router.put("/body/items-and-user/{item_id}")
async def update_item_with_user(
    item_id: int,  # path parameter
    item: Item,  # model in body
    user: User,  # model in body
    q: str | None = None,  # optional singular value in querysting
    importance: Annotated[
        int | None, Body()
    ] = None,  # optional singular value explicity in body
):
    results = {"item_id": item_id, "item": item, "user": user, "importance": importance}
    return results
