from typing import Protocol, TypedDict, TypeVar

T = TypeVar("T")

class SupportsClose(Protocol):
    def close(self) -> None: ...

class User(TypedDict):
    id: int
    name: str
    active: bool

def first(items: list[T]) -> T | None:
    return items[0] if items else None

print(first([1,2,3]))
