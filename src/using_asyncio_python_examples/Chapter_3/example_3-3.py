"""If you need to run asyncio code together with blocking code, you can run the blocking code on a separate thread."""

import asyncio
import time


def get_time() -> str:
    return f"Timestamp: {time.strftime('%X')}"


def regular_function() -> int:
    """The function runs synchronously: it cannot be suspended like coroutines; therefore it will block the thread
    in which it runs until it returns.
    """
    sleep_time = 3
    print(f"{get_time()} - Hello from regular function!")
    time.sleep(sleep_time)
    print(f"{get_time()} - Bye from regular function!")
    return sleep_time


async def async_function() -> int:
    sleep_time = 2
    print(f"{get_time()} - Hello from async function!")
    await asyncio.sleep(sleep_time)
    print(f"{get_time()} - Bye from async function!")
    return sleep_time


async def main() -> None:
    print(f"{get_time()} - Starting main function.")

    # Since we run the blocking function in a separate thread, we don't block the current thread and can continue
    # executing other tasks on it. This allows both functions to make progress concurrently.
    tasks_results = await asyncio.gather(asyncio.to_thread(regular_function), async_function())

    print(f"{get_time()} - Blocking function slept for: {tasks_results[0]}s, Async function for: {tasks_results[1]}s.")


if __name__ == "__main__":
    asyncio.run(main())
