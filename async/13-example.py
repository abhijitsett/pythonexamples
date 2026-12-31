# Safe - No race

import asyncio
import time
import logging

start_time = time.monotonic()

def log(msg: str):
  print(f"[{time.monotonic() - start_time:5.2f}s] {msg}")

async def make_item(item: str = "coffee", brew: float = 2.0, fail: bool = False) -> str:
    try:
        await asyncio.sleep(brew)
    except asyncio.CancelledError:
        log(f"{item}: thrown out")
        raise
    if fail:
        raise RuntimeError(f"out of {item}")
    return item


board = {"cups": 0}
board_lock = asyncio.Lock()


async def serve_safe(board_lock: asyncio.Lock, board: dict):
    await make_item(brew=0)
    async with board_lock:
        current = board["cups"]
        await asyncio.sleep(0)
        board["cups"] = current + 1

async def main():
    await asyncio.gather(*(serve_safe(board_lock, board) for _ in range(100)))
    log(f"with lock: {board['cups']} (expected 100)")

if __name__ == "__main__":
  asyncio.run(main())
