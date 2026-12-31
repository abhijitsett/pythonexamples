# Retry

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


async def brew_with_retry(cafe: str, attempts: int = 4, per_attempt_timeout: float = 2.0) -> str:
    for attempt in range(1, attempts + 1):
        brew = random.choice([0.5, 1.0, 5.0])
        logging.info(f"attempt {attempt}/{attempts} at {cafe}: will take {brew}s")
        try:
            async with asyncio.timeout(per_attempt_timeout):
                return await make_item(cafe, brew=brew)
        except asyncio.TimeoutError:
            logging.info(f"attempt {attempt}: too slow")
    raise RuntimeError(f"{cafe}: gave up")


async def main():
    start_time = time.monotonic()
    try:
        coffee = await brew_with_retry("Grindhouse")
        logging.info(f"success: {coffee}")
    except RuntimeError as error:
        logging.info(f"failure: {error}")

if __name__ == "__main__":
    asyncio.run(main())