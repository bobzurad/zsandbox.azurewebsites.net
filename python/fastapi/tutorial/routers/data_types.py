from datetime import datetime, date, time, timedelta
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Body
from pydantic import BaseModel

router = APIRouter()


class Item(BaseModel):
    item_id: UUID
    name: Annotated[str, Body(min_length=1)]
    batch_number: Annotated[int, Body(ge=1)]
    start_datetime: Annotated[datetime, Body()]
    end_datetime: Annotated[datetime, Body()]
    process_after: Annotated[timedelta, Body()]
    repeat_at: Annotated[time | None, Body()] = None


class UpdateItemResponseModel(Item):
    start_process: datetime
    duration: timedelta


# declaring response_model in @router annotation allows FastAPI to validate/format the data in the response
# setting a return type on update_item() allows the compiler and tooling to ensure the proper type is returned in the response
@router.put("/data-types/item/{item_id}", response_model=UpdateItemResponseModel)
async def update_item(item: Item) -> UpdateItemResponseModel:
    # model_dump() converts the pydantic model into a python dict
    # ** unpacks that dict into individual key=value pairs
    response_model = UpdateItemResponseModel(**item.model_dump())
    response_model.start_process = item.start_datetime + item.process_after
    response_model.duration = item.end_datetime - item.start_datetime
    return response_model
