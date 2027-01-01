"""Run coroutine objects using ``asyncio.run``."""

import asyncio
import time


def get_time() -> str:
    return f"Timestamp: {time.strftime('%X')}"


async def greetings() -> None:
    """Print time information and greetings.

    ``async def`` defines a coroutine function, which returns a coroutine object.
    """
    start = time.perf_counter()
    print(f"Timestamp: {get_time()} - Hello!")
    await asyncio.sleep(2)  # will block the current coroutine until sleep returns.
    end = time.perf_counter()
    print(f"Timestamp: {get_time()} - Bye!")
    print(f"Execution took: {end - start:.2f}s.")


if __name__ == "__main__":
    coro = greetings()  # calling the coroutine function returns a coroutine object
    asyncio.run(coro)  # which can be run by asyncio.run
