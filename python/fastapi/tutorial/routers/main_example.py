import string
import random

from typing import Annotated, Final

from fastapi import APIRouter, Path, Body, Query, Cookie
from pydantic import BaseModel

router = APIRouter()

ITEM_ID_LENGTH: Final[int] = 12


class BaseItem(BaseModel):
    name: Annotated[str, Body(min_length=1, max_length=200)]  # required, in body
    description: Annotated[str | None, Body(max_length=1000)] = (
        None  # optional, in body
    )
    price: Annotated[float, Body(gt=0)]  # required, in body, must be greater than 0
    tax_percentage: Annotated[float, Body(gt=0)] = (
        0.055  # not required because of default value, in body
    )
    tags: Annotated[list[str], Body()] = []  # not required, in body
    ad_id: Annotated[str | None, Cookie()] = None  # not required, in cookie


class Item(BaseItem):
    # model properties
    item_id: Annotated[
        str, Body(min_length=ITEM_ID_LENGTH, max_length=ITEM_ID_LENGTH)
    ]  # required, in body

    # hash function to ensure unique sets by item_id
    def __hash__(self):
        return hash(self.item_id)

    # eq function to compare models by item_id
    def __eq__(self, other):
        return isinstance(other, self.__class__) and other.item_id == self.item_id


# function to generate item_id
def generate_item_id() -> str:
    return "".join(
        random.choices(string.ascii_letters + string.digits, k=ITEM_ID_LENGTH)
    )


# function to get item
def get_item(item_id: str) -> Item | None:
    # one-liner way to do the same thing:
    #   return next((item for item in items if item.item_id == item_id), None)
    for item in items:
        if item.item_id == item_id:
            return item

    return None


# set of items
items = {
    Item(item_id=generate_item_id(), name="apple", price=0.25),
    Item(
        item_id=generate_item_id(),
        name="banana",
        description="green and ripe",
        price=0.49,
        tags=["fruit"],
        ad_id="98765",
    ),
}


# REST: get items
@router.get("/main/items/")
async def get_items() -> set[Item]:
    return items


# REST: create item
@router.post("/main/create_item/")
async def create_item(base_item: BaseItem) -> Item:
    new_item = Item(item_id=generate_item_id(), **base_item.model_dump())
    items.add(new_item)
    return new_item


# REST: update item
@router.put("/main/update_item/{item_id}")
async def update_item(updated_item: Item) -> Item | str:
    item = get_item(updated_item.item_id)
    if item:
        items.remove(item)
        items.add(updated_item)
        return updated_item
    else:
        # TODO: don't return str. instead throw an "item not found" error response
        return "item id " + str(updated_item.item_id) + " was not found"


# REST: delete item
@router.delete("/main/delete_item/{item_id}")
async def delete_item(
    item_id: Annotated[str, Path(min_length=ITEM_ID_LENGTH, max_length=ITEM_ID_LENGTH)],
) -> str:
    item = get_item(item_id)
    if item:
        items.remove(item)
        return "item id " + str(item_id) + " deleted"
    else:
        return "item id " + str(item_id) + " was not found"
