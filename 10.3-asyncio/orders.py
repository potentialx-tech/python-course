# asyncio: lots of waiting on a single thread
import asyncio
import time

ORDERS = {"coffee": 2, "tea": 1, "cocoa": 3}


async def prepare(drink: str, seconds: int) -> str:
    print(f"Started: {drink}")
    await asyncio.sleep(seconds)
    print(f"Ready: {drink}")
    return drink


async def main() -> None:
    start = time.perf_counter()
    tasks = [prepare(drink, secs) for drink, secs in ORDERS.items()]
    results = await asyncio.gather(*tasks)
    print(results)
    print(f"Time: {time.perf_counter() - start:.1f} s")


asyncio.run(main())
