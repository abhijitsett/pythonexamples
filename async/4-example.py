# Concurrent with gather()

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
    
    drink_coffee_task = asyncio.create_task(make_item('coffee',2.0))
    drink_tea_task = asyncio.create_task(make_item('tea',1.5))

    drink_coffee, drink_tea = await asyncio.gather(drink_coffee_task, drink_tea_task)
    
    print(f"gather: {drink_coffee} + {drink_tea} — took {time.monotonic() - start_time:.2f}s")

if __name__ == "__main__":
    asyncio.run(main())