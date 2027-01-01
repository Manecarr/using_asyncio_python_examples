"""A coroutine object can be started manually by calling its send method with None.
Subsequent calls to send can be used to pass values to the suspended coroutine."""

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


async def async_fn() -> int:
    print(f"{get_time()} - Hello from a coroutine!")
    msg = await Suspend()
    print(f"{get_time()} - Coroutine received this message: {msg}")
    return 42


if __name__ == "__main__":
    coro = async_fn()
    coro.send(None)  # Start running the coroutine until the first suspension point
    # Like generators we can also use send to set values in the variables where the yield expression is present.
    try:
        # Send will propagate from the point where the coroutine is suspended (await Suspend()) to Suspend.__await__
        coro.send("Bye")
    # Like generators, coroutine objects raise StopIteration when they complete.
    # The return value is available through the exception's value attribute.
    except StopIteration as exc:
        print(f"The coroutine returned the value: {exc.value}")
