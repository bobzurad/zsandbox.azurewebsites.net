from typing import Annotated

from fastapi import APIRouter, Cookie

router = APIRouter()


@router.get("/cookie/items/")
async def read_items(ads_id: Annotated[str | None, Cookie()] = None):
    return {"ads_id": ads_id}
