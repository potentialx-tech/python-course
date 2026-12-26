# Project: a concurrent downloader with asyncio
import asyncio
import time

import httpx

URLS = [f"http://localhost:8000/page/{n}" for n in range(1, 21)]
LIMIT = asyncio.Semaphore(5)


def report(name: str, total: int, start: float) -> None:
    seconds = time.perf_counter() - start
    print(f"{name}: {len(URLS)} pages, {total} bytes, {seconds:.1f} s")


def download_sequential() -> int:
    total = 0
    with httpx.Client() as client:
        for url in URLS:
            total += len(client.get(url).content)
    return total


async def download(client: httpx.AsyncClient, url: str) -> int:
    async with LIMIT:
        response = await client.get(url)
    return len(response.content)


async def download_concurrent() -> int:
    async with httpx.AsyncClient() as client:
        tasks = [download(client, url) for url in URLS]
        sizes = await asyncio.gather(*tasks)
    return sum(sizes)


start = time.perf_counter()
total = download_sequential()
report("One by one", total, start)

start = time.perf_counter()
total = asyncio.run(download_concurrent())
report("Concurrent", total, start)
