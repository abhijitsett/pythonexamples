# Race condition -- No Lock

import asyncio
import logging
import time

start_time = time.monotonic()

def log(msg: str):
  print(f"[{time.monotonic() - start_time:5.2f}s] {msg}")



board = {"cups": 0}

async def make_item(item: str = "coffee", brew: float = 2.0, fail: bool = False) -> str:
    try:
        await asyncio.sleep(brew)
    except asyncio.CancelledError:
        log(f"{item}: thrown out")
        raise
    if fail:
        raise RuntimeError(f"out of {item}")
    return item

async def serve_unsafe(board: dict):
    await make_item(brew=0)
    current = board["cups"]
    await asyncio.sleep(0)
    board["cups"] = current + 1


async def main():
    await asyncio.gather(*(serve_unsafe(board) for _ in range(100)))
    log(f"no lock: {board['cups']} (expected 100)")

if __name__ == "__main__":
  asyncio.run(main())
  