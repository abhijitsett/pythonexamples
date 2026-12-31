
# Coroutines & await

import asyncio
import time


start_time = time.monotonic()

def log(message: str) -> None:
    elapsed = time.monotonic() - start_time
    print(f"[{elapsed:6.2f}s] {message}")

def make_item(item: str = "coffee", brew: float = 2.0, fail: bool = False) -> str:
    time.sleep(brew)
    if fail:
        raise RuntimeError(f"out of {item}")
    return item

no_result = make_item()
print(no_result)

async def make_item(item: str = "coffee", brew: float = 2.0, fail: bool = False) -> str:
    try:
        await asyncio.sleep(brew)
    except asyncio.CancelledError:
        log(f"{item}: thrown out")
        raise
    if fail:
        raise RuntimeError(f"out of {item}")
    return item

no_result2 =  asyncio.run(make_item())
print(no_result2)