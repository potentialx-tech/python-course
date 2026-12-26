# The GIL: threads with CPU-bound work
import time
from concurrent.futures import ThreadPoolExecutor


def count(n: int) -> int:
    total = 0
    for i in range(n):
        total += i
    return total


N = 10_000_000
start = time.perf_counter()
for _ in range(4):
    count(N)
print(f"One by one: {time.perf_counter() - start:.1f} s")

start = time.perf_counter()
with ThreadPoolExecutor(max_workers=4) as executor:
    executor.map(count, [N] * 4)
print(f"With 4 threads: {time.perf_counter() - start:.1f} s")
