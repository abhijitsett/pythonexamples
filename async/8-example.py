# Timeouts

import asyncio
import time
import random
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
    
    brew=random.choice([0.5,10.0,5.0])
    # logging.info(f"Beanery: will take {brew}s")
    # try:
    #     coffee = await asyncio.wait_for(make_item("Beanery", brew=brew), timeout=2.0)
    #     logging.info(f"got: {coffee}")
    # except asyncio.TimeoutError:
    #     logging.info("too slow, making instant coffee")

    try:
        async with asyncio.timeout(2.0):
            coffee = await make_item('coffee',brew=brew)
            logging.info(f"got: {coffee}")
    except asyncio.TimeoutError:
         logging.info("too slow, making instant coffee")


if __name__ == "__main__":
    asyncio.run(main())