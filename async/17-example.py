# TaskGroup

import asyncio


async def make_item(item: str, delay: float, fail: bool = False) -> str:
  try:
    await asyncio.sleep(delay)
    if fail:
      raise RuntimeError(f"Out of {item}!")
    return item
  except asyncio.CancelledError:
    print(f"{item}: cancelled because a sibling failed")
    raise


async def main():
  try:
    async with asyncio.TaskGroup() as tg:
      tg.create_task(make_item("coffee", 2.0))  # Will get cancelled at 0.5s
      tg.create_task(make_item("toast", 0.5, fail=True))  # Fails at 0.5s
  except* RuntimeError as eg:
    for err in eg.exceptions:
      print(f"Caught error: {err}")


if __name__ == "__main__":
  asyncio.run(main())
