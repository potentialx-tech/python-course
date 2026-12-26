# Threads: waiting for several answers at once
import time
from concurrent.futures import ThreadPoolExecutor

WEATHER = {"Austin": 88, "Seattle": 61, "Boston": 70, "Denver": 75}


def fetch(city: str) -> str:
    time.sleep(1)  # pretends to be a slow server
    return f"{city}: {WEATHER[city]} °F"


start = time.perf_counter()
with ThreadPoolExecutor(max_workers=4) as executor:
    for answer in executor.map(fetch, WEATHER):
        print(answer)
print(f"Time: {time.perf_counter() - start:.1f} s")
