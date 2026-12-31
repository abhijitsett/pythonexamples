# Queue

import asyncio
import time
import random
import logging

log=logging.basicConfig(level=logging.DEBUG)

import asyncio


# Producer: adds items to the queue
async def producer(queue: asyncio.Queue):
  for item in [1, 2, 3, 4]:
    await asyncio.sleep(0.2)
    await queue.put(item)
    print(f"Produced: {item}")

  # Send one None per worker so both stop cleanly
  await queue.put(None)
  await queue.put(None)


# Consumer: pulls and processes items from the queue
async def consumer(queue: asyncio.Queue, name: str):
  while True:
    item = await queue.get()
    if item is None:
      queue.task_done()
      break

    await asyncio.sleep(0.5)  # Simulate work
    print(f"  {name} processed: {item}")
    queue.task_done()


async def main():
  queue = asyncio.Queue()

  # Start 1 producer and 2 concurrent consumers
  await asyncio.gather(
      producer(queue),
      consumer(queue, "Worker-1"),
      consumer(queue, "Worker-2"),
  )
  print("All work finished!")


if __name__ == "__main__":
  asyncio.run(main())
