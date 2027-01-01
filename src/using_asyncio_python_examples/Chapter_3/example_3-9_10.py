"""The ``throw`` method of a coroutine is generally used for cancelling tasks, where the ``asyncio.CancelledError``
is raised as exception.
"""

import asyncio
import time
from collections.abc import Generator


def get_time() -> str:
    return f"Timestamp: {time.strftime('%X')}"


class Suspend:
    """An **awaitable** implements the ``__await__`` method.

    The class is used to demonstrate how awaitables can be used together with coroutines and return a value to it.
    """

    def __await__(self) -> Generator[str, str, str]:
        print(f"{get_time()} - Start sleeping...")
        time.sleep(1)
        print(f"{get_time()} - Sleeping  ended.")
        try:
            msg = yield "I slept"
        except asyncio.CancelledError as exc:
            print(f"{get_time()} - Sleeper was cancelled: {exc}")
            raise
        print(f"{get_time()} - {msg} from sleeper!")
        return "Sleeper says bye!"


class ExampleException(Exception):
    """Example exception to be thrown to a coroutine manually."""


async def async_fn() -> int:
    print(f"{get_time()} - Hello from a coroutine!")
    try:
        msg = await Suspend()
    except asyncio.CancelledError as exc:
        print(f"{get_time()} - The coroutine was cancelled: {exc}")
        raise
    print(f"{get_time()} - Coroutine received this message: {msg}")
    return 42


if __name__ == "__main__":
    coro = async_fn()
    coro.send(None)  # Start running the coroutine until the first suspension point
    try:
        coro.throw(asyncio.CancelledError("We want to stop the coroutine manually."))
    except asyncio.CancelledError as exc:
        print(f"{get_time()} - The coroutine raised the exception: {exc}")
