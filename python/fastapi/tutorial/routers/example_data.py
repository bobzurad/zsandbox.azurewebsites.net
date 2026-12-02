from typing import Annotated

from fastapi import APIRouter, Body
from pydantic import BaseModel, Field

router = APIRouter()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float = 0

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Foo",
                    "description": "a very nice Item",
                    "price": 35.4,
                    "tax": 3.2,
                }
            ]
        },
        "extra": "forbid",  # forbid extra fields on the model from being sent to the server
    }


# uses Item
@router.put("/example-data/items/{item_id}")
async def update_item(item_id: int, item: Item):
    results = {"item_id": item_id, "item": item}
    return results


class Item2(BaseModel):
    name: str = Field(examples=["Foo"])
    description: str | None = Field(default=None, examples=["A very nice Item"])
    price: float = Field(examples=[35.4])
    tax: float = Field(default=0, examples=[3.2])

    model_config = {"extra": "forbid"}


# uses Item2
@router.put("/example-data/items2/{item_id}")
async def update_item2(item_id: int, item: Item2):
    results = {"item_id": item_id, "item": item}
    return results


# example data declared in parameter body
@router.put("/example-data/items3/{item_id}")
async def update_item3(
    item_id: int,
    item: Annotated[
        Item,
        Body(
            examples=[
                {
                    "name": "Foo",
                    "description": "A very nice Item",
                    "price": 35.4,
                    "tax": 3.2,
                }
            ],
        ),
    ],
):
    results = {"item_id": item_id, "item": item}
    return results
