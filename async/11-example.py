# Backpressure

import asyncio
import time

start = time.monotonic()


def log(msg: str):
  print(f"[{time.monotonic() - start:5.2f}s] {msg}")


async def producer(queue: asyncio.Queue):
  for item in range(1, 6):
    log(f"Producer trying to put {item} (queue size: {queue.qsize()}/2)")
    # Pauses here automatically once 2 items are inside the queue!
    await queue.put(item)
    log(f"Producer added {item}       (queue size: {queue.qsize()}/2)")
    await asyncio.sleep(0.1)

  await queue.put(None)  # Shutdown signal


async def consumer(queue: asyncio.Queue):
  while True:
    item = await queue.get()
    if item is None:
      queue.task_done()
      break

    log(f"  Consumer picked up {item} (queue size: {queue.qsize()}/2)")
    await asyncio.sleep(0.6)  # Slow processing
    log(f"  Consumer finished  {item}")
    queue.task_done()


async def main():
  # Cap the queue at 2 items max
  queue = asyncio.Queue(maxsize=2)
  await asyncio.gather(producer(queue), consumer(queue))


if __name__ == "__main__":
  asyncio.run(main())
