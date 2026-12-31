# Event — customers wait, cafe opens, then order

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


doors_open = asyncio.Event()
print(doors_open.is_set())  # False


async def customer(doors_open: asyncio.Event, customer_name: str):
    log(f"{customer_name}: waiting outside  | event is_set={doors_open.is_set()}")
    await doors_open.wait() # function waits here until set() is called!
    log(f"{customer_name}: going in         | event is_set={doors_open.is_set()}")
    await make_item(f"{customer_name}'s order", brew=0.3)
    log(f"{customer_name}: served")


async def open_cafe(doors_open: asyncio.Event):
    log(f"café: getting ready...     | event is_set={doors_open.is_set()}")
    await asyncio.sleep(1.0)
    log(f"café: doors open!          | event is_set={doors_open.is_set()}  (before set)")
    doors_open.set()
    log(f"café: set() called         | event is_set={doors_open.is_set()}  (after set)")


async def main():
 customers = [asyncio.create_task(customer(doors_open, f"customer-{index}")) for index in range(4)]
 cafe = asyncio.create_task(open_cafe(doors_open))
 await asyncio.gather(cafe, *customers)

if __name__ == "__main__":
  asyncio.run(main())