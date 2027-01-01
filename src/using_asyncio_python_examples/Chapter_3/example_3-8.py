"""Other than ``send``, coroutine have the ``throw`` method to raise the given exception inside the coroutine at the
point where it suspended.
"""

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
        msg = yield "I slept"
        print(f"{get_time()} - {msg} from sleeper!")
        return "Sleeper says bye!"


class ExampleException(Exception):
    """Example exception to be thrown to a coroutine manually."""


async def async_fn() -> int:
    print(f"{get_time()} - Hello from a coroutine!")
    msg = await Suspend()
    print(f"{get_time()} - Coroutine received this message: {msg}")
    return 42


if __name__ == "__main__":
    coro = async_fn()
    coro.send(None)  # Start running the coroutine until the first suspension point
    try:
        # At the next suspension, the exception will be raised. Note that as with `send` also the exception
        # will be propagated
        coro.throw(ExampleException("We want to stop the coroutine manually."))
    except ExampleException as exc:
        print(f"{get_time()} - The coroutine raised the exception: {exc}")
