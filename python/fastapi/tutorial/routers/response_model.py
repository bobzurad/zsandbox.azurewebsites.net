from typing import Any

from fastapi import APIRouter, Response
from fastapi.responses import JSONResponse, RedirectResponse
from pydantic import BaseModel, EmailStr

router = APIRouter()


# BaseUser does not contain password
class BaseUser(BaseModel):
    username: str
    email: EmailStr
    full_name: str | None = None


# We only need the password on the input model
class UserIn(BaseUser):
    password: str


# set BaseUser as return type so that input model (UserIn) can be returned, but filtered down to the BaseUser (without the password)
# setting a return type allows FastAPI to:
#   - validate the returned data
#   - add JSON Schema for the response
#   - serialize the returned data to JSON using Pydantic
@router.post("/response_model/user/")
async def create_user(user: UserIn) -> BaseUser:
    return user


# return a Response directly
@router.get("/response_model/teleport")
async def get_portal(teleport: bool) -> Response:
    if teleport:
        return RedirectResponse(url="https://www.zurad.net")
    return JSONResponse(content={"message": "Here's your interdementional portal."})


# ---- Response model when data returned doesn't exactly match ----


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float = 10.5
    tags: list[str] = []


# some items have fields that are intentionally omitted
items = {
    "foo": {"name": "Foo", "price": 29.95},
    "bar": {"name": "Bar", "description": "The bartenders", "price": 62, "tax": 20.2},
    "baz": {"name": "Baz", "description": None, "price": 50.2, "tax": 10.5, "tags": []},
}


# only return object props that have a value
# other options include:
#   - response_model_exclude_defaults=True
#   - response_model_exclude_none=True
@router.get(
    "/response_model/items/{item_id}",
    response_model=Item,  # set response_model for validation and schema
    response_model_exclude_unset=True,  # exclude items from model that have no value
)
# return type Any because the actual data returned will vary depending on what fields have values
async def read_item(item_id: str) -> Any:
    return items[item_id]
