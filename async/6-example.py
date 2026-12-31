# Cancel after a timeout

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
    
    drink_coffee_task = asyncio.create_task(make_item('coffee',10.0))
    drink_tea_task = asyncio.create_task(make_item('tea',5))

    logging.info(f"done() right after create: {drink_tea_task.done()}")
    logging.info(f"done() right after create: {drink_coffee_task.done()}")

    await asyncio.sleep(1.5)
    drink_coffee_task.cancel(msg="café closing")

    try:
        await drink_coffee_task
    except asyncio.CancelledError as error:
        logging.info(f"caught CancelledError: {error}")

    logging.info(f"cancelled() -> {drink_coffee_task.cancelled()}")

if __name__ == "__main__":
    asyncio.run(main())