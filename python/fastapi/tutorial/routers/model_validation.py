from typing import Annotated

from fastapi import APIRouter, Body
from pydantic import BaseModel, Field, HttpUrl

router = APIRouter()

# This file contains examples for validating pydantic models (and nested models).


class Image(BaseModel):
    url: HttpUrl
    name: str


class Item(BaseModel):
    name: str
    description: str | None = Field(
        default=None, title="The description of the item", max_length=300
    )
    price: float = Field(gt=0, description="The price must be greater than 0")
    tax: float | None = None
    tags: set[str] = set()  # set guarantees unique keys, a list does not
    images: list[Image] | None = None


class Offer(BaseModel):
    name: str
    description: str | None = None
    price: float
    items: list[Item]


@router.put("/model-validation/items/{item_id}")
async def update_item(
    item_id: int, item: Annotated[Item, Body(embed=True)]
):  # embed=True expects that the incoming Item model will wrapped in a JSON object with a key of "item" (ex: "item" { ... })
    results = {"item_id": item_id, "item": item}
    return results


@router.post("/model-validation/offers/")
async def create_offer(offer: Offer):
    return offer


@router.post("/model-validation/images/multiple/")
async def create_multiple_images(images: list[Image]):
    return images


# client sends JSON, so all incoming keys are strings
# FastAPI will automatically convert JSON input to numeric types when specified
# a 422 error will be returned if keys and values can't be parsed to their specified numeric types
@router.post("/model-validation/index-weights/")
async def create_index_weights(weights: dict[int, float]):
    # weights is a dictionary of int keys and float values
    return weights
