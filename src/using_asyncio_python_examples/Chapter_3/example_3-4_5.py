"""The keyword ``async def`` defines a **coroutine function**. When a coroutine function is returned
its body is not run; instead a **coroutine object** is returned.
"""

import asyncio
import types


async def async_fn() -> int:
    print("Hello from a coroutine!")
    return 42


if __name__ == "__main__":
    coro = async_fn()
    print(f"Type of async_fn: {type(async_fn)}\nType of async_fn(): {type(coro)}.")
    print(f"async_fn() is a Coroutine: {isinstance(coro, types.CoroutineType)}")
    # coro() -> does not work: to start the coroutine you need to use `send.None`. This is managed by an event loop.
    asyncio.run(coro)
