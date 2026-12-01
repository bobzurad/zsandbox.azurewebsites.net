import random
from typing import Annotated
from fastapi import APIRouter, Query
from pydantic import AfterValidator

router = APIRouter()

fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]

data = {
    "isbn-9781529046137": "The Hitchhiker's Guide to the Galaxy",
    "imdb-tt0371724": "The Hitchhiker's Guide to the Galaxy",
    "isbn-9781439512982": "Isaac Asimov: The Complete Stories, Vol. 2",
}


# custom validator function
def check_valid_id(id: str):
    if not id.startswith(("isbn-", "imdb-")):
        raise ValueError("Invalid ID format, must start with isbn- or imdb-")
    return id


@router.get("/query/data/")
async def read_data(id: Annotated[str | None, AfterValidator(check_valid_id)] = None):
    if id:
        item = data.get(id)
    else:
        # will be called if id is not provided (because it can be None)
        id, item = random.choice(list(data.items()))
    return {"id": id, "name": item}


@router.get("/query/items/")
async def read_items(
    skip: int = 0,  # FastAPI will convert the query string to an int
    limit: int = 10,  # FastAPI will convert the query string to an int
    q: Annotated[
        str | None,
        Query(
            title="Query string",
            description="this is a query string",
            alias="q",  # if you want the client to use a different query parameter name, set it here
            min_length=1,
            max_length=50,
            deprecated=True,
        ),
    ] = None,
    q2: Annotated[list[str] | None, Query(min_length=1, max_length=50)] = None,
):
    # q2 will be multiple q2 query parameters ?q2=foo&q2=bar
    results = fake_items_db[skip : skip + limit]
    if q:
        results.update({"q": q})
    if q2:
        results.update({"q2": q2})
    return results


@router.get("/query/items/{item_id}")
async def read_item(
    item_id: str, needy: str, q: str | None = None, short: bool = False
):
    # needy is a required query parameter because it has no default value
    # q is a completely optional query parameter because it can be None
    # short is an optional query parameter with a default value
    item = {"item_id": item_id, "needy": needy}
    if q:
        item.update({"q": q})
    if not short:
        item.update(
            {"description": "This is an amazing item that has a long description!"}
        )
    return item
