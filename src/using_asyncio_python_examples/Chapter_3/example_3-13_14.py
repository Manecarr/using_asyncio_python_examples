"""We have already seen that a convenient way to schedule tasks in using ``asyncio.create_task``"""

import asyncio
import time


def get_time() -> str:
    return f"Timestamp: {time.strftime('%X')}"


async def do_something(x: int) -> int:
    print(f"{get_time()} - Task {x} is doing something...")
    await asyncio.sleep(2)
    return x


async def main() -> None:
    tasks = []
    for i in range(5):
        tasks.append(asyncio.create_task(do_something(i + 1)))
    for task in tasks:
        res = await task
        print(f"{get_time()} - Task {res} returned {res}.")


async def main_gather() -> None:
    """When running multiple tasks ``asyncio.gather`` is convenient."""
    results = await asyncio.gather(*[do_something(i + 1) for i in range(5)])
    for idx, i in enumerate(results):
        print(f"{get_time()} - Task {idx + 1} returned {i}.")


async def main_task_group() -> None:
    """To run related tasks you can also use ``asyncio.TaskGroup``, which makes more convenient to wait for all the
    tasks.
    """
    tasks = []
    async with asyncio.TaskGroup() as tg:
        for i in range(5):
            tasks.append(tg.create_task(do_something(i + 1)))
    # await is already called by the context manager
    for task in tasks:
        print(f"{get_time()} - Task {task.result()} returned {task.result()}.")


if __name__ == "__main__":
    print("Run 1")
    asyncio.run(main())
    print("\nRun 2")
    asyncio.run(main_gather())
    print("\nRun 3")
    asyncio.run(main_task_group())
