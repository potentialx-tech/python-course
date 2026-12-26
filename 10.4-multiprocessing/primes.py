# Multiprocessing: using every core
import os
import time
from concurrent.futures import ProcessPoolExecutor

CHUNKS = [(i, i + 125_000) for i in range(0, 1_000_000, 125_000)]


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


def count_primes(chunk: tuple[int, int]) -> int:
    start, end = chunk
    return sum(1 for n in range(start, end) if is_prime(n))


def main() -> None:
    print(f"Cores: {os.cpu_count()}")
    start = time.perf_counter()
    total = sum(map(count_primes, CHUNKS))
    seconds = time.perf_counter() - start
    print(f"One by one: {total} primes in {seconds:.1f} s")

    start = time.perf_counter()
    with ProcessPoolExecutor() as executor:
        total = sum(executor.map(count_primes, CHUNKS))
    seconds = time.perf_counter() - start
    print(f"With processes: {total} primes in {seconds:.1f} s")


if __name__ == "__main__":
    main()
