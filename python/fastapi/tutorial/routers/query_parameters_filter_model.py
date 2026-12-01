from datetime import date
from typing import Annotated, Any, Literal

from fastapi import APIRouter, Query
from pydantic import BaseModel, Field

router = APIRouter()


class FilterParams(BaseModel):
    model_config = {
        "extra": "forbid"
    }  # forbids any extra query parameters from being sent

    limit: int = Field(100, gt=0, le=100)
    offset: int = Field(0, ge=0)
    order_by: Literal["created_at", "updated_at"] = "created_at"
    tags: list[str] = []


@router.get("/query_filter_model/items/")
async def read_items(filter_query: Annotated[FilterParams, Query()]):
    return filter_query


class Pagination(BaseModel):
    limit: int = Field(10, ge=1)
    offset: int = Field(0, ge=0)


class Filters(BaseModel):
    tags: list[str] = []


class DateRange(BaseModel):
    start: date
    end: date


@router.get("/query_filter_model/items2/")
async def read_items2(
    pagination: Annotated[Pagination, Query()],
    filters: Annotated[Filters, Query()],
    search: str | None = None,  # optional
    date_range: Annotated[DateRange | None, Query()] = None,  # optional
):
    return {
        "pagination": pagination,
        "filters": filters,
        "search": search,
        "date_range": date_range,
    }
