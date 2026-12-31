# Cancel many at once

import asyncio
import time
import logging

logging.basicConfig(level=logging.DEBUG)

async def make_item(item: str = "coffee", brew: float = 2.0, fail: bool = False) -> str:
    try:
        await asyncio.sleep(brew)
    except asyncio.CancelledError:
        logging.info(f"{item}: thrown out")
        raise
    if fail:
        raise RuntimeError(f"out of {item}")
    return item


async def main():
    start_time=time.monotonic()
    cups = [asyncio.create_task(make_item(f"cup-{index}", brew=5.0)) for index in range(3)]
    await asyncio.sleep(1.0)

    for cup in cups:
        cup.cancel()

    results = await asyncio.gather(*cups, return_exceptions=True)
    for cup, outcome in zip(cups, results):
        logging.info(f"{cup.get_name()}: outcome={type(outcome).__name__}")

if __name__ == "__main__":
    asyncio.run(main())