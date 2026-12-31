# Notify all

import asyncio
import time

start_time = time.monotonic()

def log(msg: str):
  print(f"[{time.monotonic() - start_time:5.2f}s] {msg}")

async def make_item(item: str = "coffee", brew: float = 0.3) -> str:
  await asyncio.sleep(brew)
  return item

async def customer(condition: asyncio.Condition, cafe_state: dict, customer_name: str):
  # Must acquire the condition's built-in lock before waiting
  async with condition:
    log(f"{customer_name}: waiting outside | open={cafe_state['open']}")
    # Pauses & releases lock until notify_all() wakes it AND open == True
    await condition.wait_for(lambda: cafe_state["open"])
    log(f"{customer_name}: going in        | open={cafe_state['open']}")

  # Brew outside the lock so all 4 customers make their orders concurrently!
  await make_item(f"{customer_name}'s order", brew=0.3)
  log(f"{customer_name}: served")

async def open_cafe(condition: asyncio.Condition, cafe_state: dict):
  log(f"café: getting ready...    | open={cafe_state['open']}")
  await asyncio.sleep(1.0)

  async with condition:
    cafe_state["open"] = True
    log(f"café: doors open!         | open={cafe_state['open']}")
    condition.notify_all()  # Wakes up all 4 waiting customers

async def main():
  cafe_state = {"open": False}
  condition = asyncio.Condition()

  customers = [
      asyncio.create_task(customer(condition, cafe_state, f"customer-{i}"))
      for i in range(4)
  ]
  cafe = asyncio.create_task(open_cafe(condition, cafe_state))
  await asyncio.gather(cafe, *customers)

if __name__ == "__main__":
  asyncio.run(main())
