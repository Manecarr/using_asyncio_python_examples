"""Getting the same event loop."""

import asyncio


async def main() -> None:
    await asyncio.sleep(0.5)
    # Get the current event loop. The code was added in this coroutine function so that an event loop is running
    # Note that asyncio.get_running_loop is the preferred way to get the event loop within a coroutine
    loop = asyncio.get_event_loop()
    loop2 = asyncio.get_event_loop()
    print(loop is loop2)

    # Get the running loop
    running_loop = asyncio.get_running_loop()
    print(loop is running_loop)

    # Create a new event loop
    new_loop = asyncio.new_event_loop()
    print(new_loop is loop)
    # Set it as the current event loop
    asyncio.set_event_loop(new_loop)
    new_loop2 = asyncio.get_event_loop()
    print(new_loop is new_loop2)


if __name__ == "__main__":
    asyncio.run(main())
