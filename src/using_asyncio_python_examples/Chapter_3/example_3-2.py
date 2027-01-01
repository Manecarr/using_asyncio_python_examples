"""The example illustrates how an event loop is used to schedule coroutines through tasks."""

import asyncio
import signal
import time


def get_time() -> str:
    return f"Timestamp: {time.strftime('%X')}"


async def greetings() -> float:
    """Print time information and greetings.

    ``async def`` defines a coroutine function, which returns a coroutine object.
    """
    start = time.perf_counter()
    print(f"{get_time()} - Hello!")
    await asyncio.sleep(2)  # will suspend the current coroutine until sleep returns.
    end = time.perf_counter()
    print("{get_time()} - Bye!")
    exec_time = end - start
    return exec_time


def clean_up(loop: asyncio.AbstractEventLoop) -> None:
    """Cancel all pending tasks and wait for them before closing the loop.

    It is unnecessary in this example as we only have scheduled one task which is already completed. end asyncio
    We just need to handle manual interruptions of the loop; for example by sending SIGINT with the keyboard.

    If we would run more tasks, then this clean up function would become relevant.
    However in practice, it is more conventient to just use ``asyncio.run``, which takes care of cleaning up as well.
    """
    remaining_tasks = asyncio.all_tasks(loop=loop)
    for r_task in remaining_tasks:
        r_task.cancel()
    task_group = asyncio.gather(*remaining_tasks, return_exceptions=True)
    loop.run_until_complete(task_group)


if __name__ == "__main__":
    # Create a new event loop: the object that will schedule concurrent tasks.
    loop = asyncio.new_event_loop()
    # We need to set it as the current event loop as we are also using asyncio methods directly,
    # which some times do not allow to specify which loop to consider
    asyncio.set_event_loop(loop)
    # Create a coroutine
    coro = greetings()
    print(f"Type of 'coro': {type(coro)}")
    try:
        # Schedule the coroutine on the event loop: it will run at the next iteration of the loop. Return a task object
        # which can be used to monitor the status of the task.
        print(f"{get_time()} - Schedule task")
        task = loop.create_task(coro)
        print(f"Type of 'task': {type(task)}")
        # Tasks are subclasses of asyncio.Future
        print(f"Task is instance of Future: {isinstance(task, asyncio.Future)}")
        # Handle manual interruption of the loop: Ctrl-c will now cause 'task' to raise asyncio.CancelledError
        loop.add_signal_handler(signal.SIGINT, task.cancel)
        # Block the thread and wait until the task has completed.
        result = loop.run_until_complete(task)
        print(f"Execution took: {result:.2f}s.")
        print(f"{get_time()} - Task completed: {task.done()}")
    except asyncio.CancelledError:
        print("Task was manually cancelled. Exiting...")
    finally:
        clean_up(loop)
        loop.close()
