# 13 - Context Managers and the `with` Statement

## Learning Goal
Understand how context managers work, implement `__enter__` and `__exit__`, and use `contextlib`.

## Real-World Use Case
Managing database connections, file handles, temporary directories, or timing blocks in a habit tracker without leaking resources.

## Concepts
- The `with` statement protocol
- `__enter__` / `__exit__`
- `contextlib.contextmanager` decorator
- `suppress`, `closing`, `ExitStack`

## Runnable Example

```python
from contextlib import contextmanager
import time

@contextmanager
def timer(label: str):
    start = time.perf_counter()
    try:
        yield
    finally:
        duration = time.perf_counter() - start
        print(f"{label}: {duration:.4f}s")

with timer("heavy computation"):
    sum(range(1_000_000))
```

## Mini Challenge
Create a context manager `temp_file` that creates a temp file, yields its path, and deletes it on exit (even on exception).
