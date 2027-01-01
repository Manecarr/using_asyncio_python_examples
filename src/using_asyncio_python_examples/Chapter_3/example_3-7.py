"""await calls the __await__ method. If used on coroutines, it starts or resume their execution
and suspends the calling coroutine until they complete returning their return value."""

import asyncio
import time


def get_time() -> str:
    return f"Timestamp: {time.strftime('%X')}"


async def async_fn() -> int:
    print(f"{get_time()} - Hello from a coroutine!")
    await asyncio.sleep(1)
    print(f"{get_time()} - Bye from a coroutine!")
    return 42


async def main() -> int:
    print(f"{get_time()} - Start main coroutine.")
    result = await async_fn()
    print(f"{get_time()} - End main coroutine with result: {result}.")
    return result * 2


if __name__ == "__main__":
    print(f"{get_time()} - Start program.")
    res = asyncio.run(main())
    print(f"{get_time()} - End program with result: {res}.")
