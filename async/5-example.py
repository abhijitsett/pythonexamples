# Start a task, check status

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
    
    drink_coffee_task = asyncio.create_task(make_item('coffee',2.0))
    drink_tea_task = asyncio.create_task(make_item('tea',1.5))

    logging.info(f"done() right after create: {drink_tea_task.done()}")
    logging.info(f"done() right after create: {drink_coffee_task.done()}")

    cup = await drink_coffee_task  # the task actually starts running here — at the next await
    logging.info(f"done() after await: {drink_coffee_task.done()}")
    logging.info(f"result: {cup}")
   # drink_coffee, drink_tea = await asyncio.gather(drink_coffee_task, drink_tea_task)
    
  #  print(f"gather: {drink_coffee} + {drink_tea} — took {time.monotonic() - start_time:.2f}s")

if __name__ == "__main__":
    asyncio.run(main())