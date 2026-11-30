# run in terminal with "python types.py"
from typing import Any, Annotated


def get_full_name(first_name: str, last_name: str) -> str:
    full_name = first_name.title() + " " + last_name.title()
    return full_name


def get_name_with_age(name: str, age: int) -> str:
    name_with_age = name + " is this old: " + str(age)
    return name_with_age


def get_items(
    item_a: str, item_b: int, item_c: float, item_d: bool, item_e: bytes
) -> tuple[str, int, float, bool, bytes]:
    return item_a, item_b, item_c, item_d, item_e


def some_print_function(data: Any):
    print(data)


def process_items(items: list[str]):
    for item in items:
        some_print_function(item)


def process_more_items(
    items_t: tuple[int, int, str], items_s: set[bytes]
) -> tuple[tuple[int, int, str], set[bytes]]:
    return items_t, items_s


def process_items_from_dict(prices: dict[str, float]):
    for item_name, item_price in prices.items():
        print(item_name)
        print(item_price)


def process_item(item: int | str):
    # item is an int or a string
    print(item)


def say_hi(name: str | None = None):
    if name is not None:
        print(f"Hey {name}!")
    else:
        print("Hello World!")


class Person:

    is_sub = False

    def __init__(self, name: str) -> None:
        self.name = name

    def get_name(self) -> str:
        return self.name


def get_person_name(one_person: Person) -> str:
    return one_person.name


class PersonSubClass(Person):
    def __init__(self, name: str) -> None:
        super().__init__(name)
        self.is_sub = True


def is_object_sub(obj: Person):
    print(obj.is_sub)


def say_hello(name: Annotated[str, "this is an annotation"]) -> str:
    return f"Hello {name}"


print(get_full_name("john", "doe"))
print(get_name_with_age("bob", 44))

process_items(["this", "is", "a", "list", "of", "strings"])
process_items_from_dict({"apple": 0.99, "orange": 0.49})

say_hi()
say_hi("bob")

bob = Person("bob")
say_hi(bob.name)
say_hi(bob.get_name())

addy = PersonSubClass("Addison")
is_object_sub(bob)
print(bob.is_sub)
is_object_sub(addy)
print(addy.is_sub)

print(say_hello("Hudson"))
