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
