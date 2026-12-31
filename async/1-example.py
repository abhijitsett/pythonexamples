import asyncio

loop=asyncio.get_running_loop()
print(f"Running loop {loop}")
print(f"Is running {loop.is_running()}")