import random
import string
from typing import Annotated, Final, NoReturn

from fastapi import APIRouter, Cookie, HTTPException, Path, Query, status
from fastapi.responses import JSONResponse, Response
from pydantic import BaseModel, Field

router = APIRouter(prefix="/main", tags=["main"])

ITEM_ID_LENGTH: Final[int] = 12


class ItemBase(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    description: str | None = Field(default=None, max_length=1000)
    price: float = Field(gt=0)
    tax_percentage: float = Field(default=0.055, gt=0)
    tags: list[str] = Field(default=[])


class Item(ItemBase):
    # item_id is the dict key
    item_id: str = Field(min_length=ITEM_ID_LENGTH, max_length=ITEM_ID_LENGTH)
    ad_id: str | None = Field(default=None)


# function to generate item_id
def generate_item_id() -> str:
    return "".join(
        random.choices(string.ascii_letters + string.digits, k=ITEM_ID_LENGTH)
    )


# function to raise exception when item_id is not found
def raise_item_id_not_found_exception(item_id: str) -> NoReturn:
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="item id " + str(item_id) + " was not found",
        headers={"X-Error": "Item lookup failed"},
    )


# items keyed by item_id, so lookup is O(1) and insertion order is preserved
items: dict[str, Item] = {
    item.item_id: item
    for item in [
        Item(item_id=generate_item_id(), name="apple", price=0.25),
        Item(
            item_id=generate_item_id(),
            name="banana",
            description="green and ripe",
            price=0.49,
            tags=["fruit"],
            ad_id="98765",
        ),
    ]
}


# REST: get items
@router.get("/items/")
async def get_items() -> list[Item]:
    return list(items.values())


# REST: create item
# status_code in method decorator documents the default response
@router.post("/item/", status_code=status.HTTP_201_CREATED)
async def create_item(item_base: ItemBase) -> Item:
    new_item = Item(item_id=generate_item_id(), **item_base.model_dump())
    items[new_item.item_id] = new_item
    return new_item


# REST: update item
# responses in method decorator documents types of responses returned
@router.put(
    "/item/{item_id}",
    responses={
        200: {},
        404: {"description": "item_id Not Found"},
        409: {"description": "item_id Mismatch"},
    },
)
async def update_item(
    item_id: Annotated[str, Path()],
    updated_item: Item,
) -> Item:
    # check for mismatched item_id
    if item_id != updated_item.item_id:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Path parameter item_id does not match item_id in Body",
            headers={"X-Error": "item_id mismatch"},
        )

    if item_id not in items:
        raise_item_id_not_found_exception(item_id)

    items[item_id] = updated_item
    return updated_item


# REST: delete item
@router.delete(
    "/item/{item_id}",
    responses={200: {}, 204: {}, 404: {"description": "item_id not found"}},
)
async def delete_item(
    item_id: Annotated[str, Path(min_length=ITEM_ID_LENGTH, max_length=ITEM_ID_LENGTH)],
    skip: Annotated[bool, Query()] = False,
) -> (
    Response
):  # specify Response as return type because it is the base class of JSONResponse
    if skip:
        return JSONResponse(
            content={"detail": "Operation skipped. Nothing was deleted."}
        )

    if items.pop(item_id, None) is None:
        raise_item_id_not_found_exception(item_id)

    return Response(status_code=status.HTTP_204_NO_CONTENT)


# REST: apply advertising id
# status_code in method decorator documents that 204 is returned
@router.put("/item/{item_id}/ad_id", status_code=status.HTTP_204_NO_CONTENT)
async def apply_ad_id(
    item_id: Annotated[str, Path()], ad_id: Annotated[str, Cookie()]
) -> Response:
    item = items.get(item_id)
    if item is None:
        raise_item_id_not_found_exception(item_id)

    item.ad_id = ad_id
    # explictly return 204 because default is 200
    return Response(status_code=status.HTTP_204_NO_CONTENT)
