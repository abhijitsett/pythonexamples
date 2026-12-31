# Worker pool

import asyncio


async def worker(name: str, queue: asyncio.Queue):
  while True:
    job = await queue.get()
    try:
      print(f"{name} processing Job-{job}")
      await asyncio.sleep(1.0)  # Simulate I/O work
    finally:
      queue.task_done()


async def main():
  queue = asyncio.Queue()

  # 1. Start a fixed pool of 2 workers
  workers = [
      asyncio.create_task(worker("Worker-1", queue)),
      asyncio.create_task(worker("Worker-2", queue)),
  ]

  # 2. Add 5 jobs to the queue
  for job in range(1, 6):
    await queue.put(job)

  # 3. Wait until all 5 jobs have been processed
  await queue.join()

  # 4. Shut down the idle workers
  for w in workers:
    w.cancel()

  print("All jobs finished!")


if __name__ == "__main__":
  asyncio.run(main())
