import random
import string

from enum import Enum
from pydantic import BaseModel

# first, a review on lists and tuples
a_list = ["this", "is", "a"]
a_list.append("list")
# output: ['a', 'very', 'basic', 'dict', 'lame']
print(a_list)

# tuples are immutable and can hold different data types
# tuples maintain the order of the items in it
a_tuple = ("this", "is", 1, ["immutable", "tuple"])  #   length is 4
print(a_tuple)
print(a_tuple[len(a_tuple) - 1])

# dicts
# dicts are unordered, but as of python 3.7, dicts maintain insertion order (mostly)
dict1 = {}  # dict[Unknown, Unknown]
dict1[1] = "one"
dict1[2] = "two"
print(dict1)  # {1: 'one', 2: 'two'}
dict2: dict[int, str] = {1: "one", 2: "two", 3: "three"}
print(dict2)  # {1: 'one', 2: 'two', 3: 'three'}

# sets
set1 = {7, 10, 9, 8}  # set[int]
set1.add(6)
# sets are unordered, so the order of output will always be different
print(set1)  # {8, 6, 9, 10, 7}

# now lets create some dicts of objects


# function helper to generate ids
def generate_id() -> str:
    return "".join(random.choices(string.ascii_letters + string.digits, k=12))


# define Item with pydantic
class Item(BaseModel):
    item_id: str
    name: str
    description: str | None = None


# dict comprehension over a throwaway list.
# the comprehension iterates the list, and for each element emits item.item_id: item
items: dict[str, Item] = {
    item.item_id: item
    for item in [
        Item(item_id=generate_id(), name="apple"),
        Item(item_id=generate_id(), name="orange", description="full of citrus"),
        Item(item_id=generate_id(), name="banana"),
    ]
}

# add another item to the dict
new_id = generate_id()
items[new_id] = Item(item_id=new_id, name="grape")

# output ex: item_id='S8ydYegjkrK9' name='apple' description=None
for item_id in items:
    print(items[item_id])

# overwrite the newly added item
items[new_id] = Item(item_id=new_id, name="grape 2")

print("\n")
for item_id in items:
    print(items[item_id])


# define another class without Pydantic
class Thing:
    def __init__(self, id: str, name: str) -> None:
        self.id = id
        self.name = name

    def __str__(self) -> str:
        return f"id={self.id}, name={self.name}"


things: dict[str, Thing] = {
    thing.id: thing
    for thing in [
        Thing(generate_id(), "book"),
        Thing(generate_id(), "tv"),
        Thing(generate_id(), "laptop"),
    ]
}

# if __str__ wasn't defined in Thing, this would output:
#   <__main__.Thing object at 0x7f31adf19160>
for id in things:
    print(things[id])

# output ex: (the generated idi)
for thing in things:
    print(thing)


# practice
things2: dict[str, Thing] = {
    thing.id: thing
    for thing in [
        Thing(generate_id(), "arnold"),
        Thing(generate_id(), "danny devito"),
        Thing(generate_id(), "emma"),
    ]
}

for thing2_id in things2:
    print(things2[thing2_id])

# another way to create a dict
things3: dict[str, Thing] = {}
for name in ["laundry", "steamdeck", "table"]:
    thing3_id = generate_id()
    things3[thing3_id] = Thing(thing3_id, name)

for id in things3:
    print(things3[id])

for x in range(5):
    print(x)


class Electronic(Thing):
    def __init__(self, id: str, name: str):
        super().__init__(id, name)


class Laptop(Electronic):
    def __init__(self, id: str, name: str):
        super().__init__(id, name)


electronic1 = Electronic(generate_id(), "tv")
laptop1 = Laptop(generate_id(), "framework")

print(f"electronic1 is a Laptop? {isinstance(electronic1, Laptop)}")
print(f"electronic1 is an Electronic? {isinstance(electronic1, Electronic)}")
print(f"electronic1 is a Thing? {isinstance(electronic1, Thing)}")


class VehicleType(Enum):
    CAR = 1
    TRUCK = 2


class Car:
    type: VehicleType
    name: str

    def __init__(self, type: VehicleType, name: str) -> None:
        self.type = type
        self.name = name

    def __str__(self) -> str:
        return f"type: {self.type}, name: {self.name}"


car1 = Car(type=VehicleType.CAR, name="Honda")
b_tuple = (1, "two", car1)

print(car1)
print(b_tuple)
