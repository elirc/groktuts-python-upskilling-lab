import concurrent.futures
import time

def heavy(n):
    time.sleep(0.5)
    return n * n

with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(heavy, range(8)))
print(results[:4])
