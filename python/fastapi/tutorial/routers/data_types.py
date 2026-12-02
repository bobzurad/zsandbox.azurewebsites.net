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


@router.put("/data-types/item/{item_id}")
async def update_item(item: Item):
    start_process = item.start_datetime + item.process_after
    duration = item.end_datetime - item.start_datetime
    return {**item.model_dump(), "start_process": start_process, "duration": duration}
