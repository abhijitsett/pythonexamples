# Sequential

import asyncio
import time


async def make_item(item: str = "coffee", brew: float = 2.0, fail: bool = False) -> str:
    try:
        await asyncio.sleep(brew)
    except asyncio.CancelledError:
        log(f"{item}: thrown out")
        raise
    if fail:
        raise RuntimeError(f"out of {item}")
    return item


async def main():
    start_time=time.monotonic()
    drink = await make_item("coffee", 2.0)
    food = await make_item("toast", 1.5)
    print(f"sequential: {drink} + {food} — took {time.monotonic() - start_time:.2f}s")

if __name__ == "__main__":
    asyncio.run(main())