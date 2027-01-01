"""Generally, you let the event loop take care of scheduling and cancelling tasks."""

import asyncio
import time


def get_time() -> str:
    return f"Timestamp: {time.strftime('%X')}"


async def do_something() -> None:
    print(f"{get_time()} - Starting doing something.")
    for i in range(5):
        print(f"{get_time()} - do_something iteration {i + 1}/5.")
        await asyncio.sleep(1 + i / 2)
    print(f"{get_time()} - Finished doing something.")


async def do_something_else() -> None:
    print(f"{get_time()} - Starting doing something else.")
    for i in range(5):
        print(f"{get_time()} - do_something_else iteration {i + 1}/5.")
        await asyncio.sleep(2)
    print(f"{get_time()} - Finished doing something else.")


async def main() -> None:
    print(f"{get_time()} - Starting main.")
    start = time.perf_counter()
    task = asyncio.create_task(do_something())
    task_else = asyncio.create_task(do_something_else())

    # For illustrative purpose only: you would use something like ``asyncio.timeout`` instead
    while True:
        if time.perf_counter() - start > 5:
            task_else.cancel()  # cancellation is not instantaneous: it will be scheduled for the next iteration
            print(f"{get_time()} - Sent cancellation to do_something_else.")
            break
        await asyncio.sleep(0.1)  # needed so that main can suspend and the other coroutines can run
    await task
    try:
        await task_else
    except asyncio.CancelledError:
        print(f"{get_time()} - do_something_else was cancelled.")
    print(f"{get_time()} - Ended main.")


if __name__ == "__main__":
    asyncio.run(main())
