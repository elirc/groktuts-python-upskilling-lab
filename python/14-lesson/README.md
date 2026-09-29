# 14 - Typing and Type Hints (Modern Python)

## Learning Goal
Use type hints effectively, understand generics, Protocol, TypedDict, and how to use mypy or pyright.

## Real-World Use Case
Making a finance tracker or API client robust and self-documenting.

## Concepts
- Basic annotations
- Optional, Union, | syntax
- Generic types (list[int])
- Protocol for structural typing
- TypedDict, Literal, TypeVar

## Example

```python
from typing import Protocol, TypedDict

class SupportsClose(Protocol):
    def close(self) -> None: ...

class User(TypedDict):
    id: int
    name: str
    active: bool

def process_users(users: list[User]) -> list[str]:
    return [u["name"] for u in users if u["active"]]
```
