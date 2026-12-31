# Semaphore

import asyncio


async def fetch(task_id: int, semaphore: asyncio.Semaphore):
  # Only 2 tasks can enter this block at the same time
  async with semaphore:
    print(f"Task {task_id} started")
    await asyncio.sleep(1.0)
    print(f"Task {task_id} finished")


async def main():
  semaphore = asyncio.Semaphore(2)  # Max 2 concurrent tasks

  # Launch 5 tasks at once, capped by the semaphore
  await asyncio.gather(*(fetch(i, semaphore) for i in range(1, 6)))


if __name__ == "__main__":
  asyncio.run(main())
