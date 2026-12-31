"""This example demonstrates one of the main challenges in writing multi-thread applications: race conditions.

A race condition happens when two or more execution units try to access and/or modify the same resource at the same
time and the outcome depends on the timing or ordering of their operations.

This is particularly relevant in preemptive multitasking environments, as the OS can interrupt and resume threads
at any time, making it possible to interleave operations between threads, potentially leading to inconsistent or
unexpected results.
"""

from __future__ import annotations

import argparse
import threading
import time
from collections.abc import Sequence
from dataclasses import dataclass, field
from enum import Enum, auto
from queue import Queue
from typing import Protocol


class TruckBotProtocol(Protocol):
    tasks: Queue[Tasks]

    def work(self) -> None: ...
    def start(self) -> None: ...
    def join(self) -> None: ...


class Tasks(Enum):
    SEND = auto()
    COLLECT = auto()
    STOP = auto()


@dataclass
class Storage:
    gold: int = field(default=0)
    wood: int = field(default=0)
    stone: int = field(default=0)
    lock: threading.Lock = field(default_factory=threading.Lock, repr=False, compare=False)

    def transfer_without_lock(self, destination: Storage, gold: int, wood: int, stone: int) -> None:
        """The race condition can happen here as x += x is not atomic but involves multiple steps.

        At any of this steps the OS can switch to another thread which can also transfer the same ``Storage``
        object.

        Here to make the race condition very probable, the operation has been decomposed into steps
        and ``time.sleep(0)`` has been added to encourage switching to another thread.
        """
        current_gold = self.gold
        current_wood = self.wood
        current_stone = self.stone

        time.sleep(0)

        self.gold = current_gold - gold
        self.wood = current_wood - wood
        self.stone = current_stone - stone

        destination.gold += gold
        destination.wood += wood
        destination.stone += stone

    def transfer(self, destination: Storage, gold: int, wood: int, stone: int) -> None:
        # Use the lock of each Storage always in the same order to avoid deadlocks
        first, second = sorted((self, destination), key=id)
        with first.lock, second.lock:
            current_gold = self.gold
            current_wood = self.wood
            current_stone = self.stone

            self.gold = current_gold - gold
            self.wood = current_wood - wood
            self.stone = current_stone - stone

            destination.gold += gold
            destination.wood += wood
            destination.stone += stone


class TruckBot(threading.Thread):
    def __init__(self) -> None:
        super().__init__(target=self.work)
        self.storage = Storage(gold=0, wood=0, stone=0)
        self.tasks: Queue[Tasks] = Queue()

    def work(self) -> None:
        global STORAGE
        while True:
            task = self.tasks.get()
            if task is Tasks.SEND:
                STORAGE.transfer(destination=self.storage, gold=10, wood=5, stone=20)
            elif task is Tasks.COLLECT:
                self.storage.transfer(destination=STORAGE, gold=10, wood=5, stone=20)
            elif task is Tasks.STOP:
                break


class TruckBotWithoutLock(TruckBot):
    def work(self) -> None:
        global STORAGE
        while True:
            task = self.tasks.get()
            if task is Tasks.SEND:
                STORAGE.transfer_without_lock(destination=self.storage, gold=10, wood=5, stone=20)
            elif task is Tasks.COLLECT:
                self.storage.transfer_without_lock(destination=STORAGE, gold=10, wood=5, stone=20)
            elif task is Tasks.STOP:
                break


def do_work(bots: Sequence[TruckBotProtocol], num_tasks: int) -> None:  # use Sequence, which is covariant
    for bot in bots:
        for _ in range(num_tasks):
            bot.tasks.put(Tasks.SEND)
            bot.tasks.put(Tasks.COLLECT)
        bot.tasks.put(Tasks.STOP)

    print("Storage before starting: ", STORAGE)
    for bot in bots:
        bot.start()

    for bot in bots:
        bot.join()

    print("Storage when all tasks have been completed: ", STORAGE)


if __name__ == "__main__":
    STORAGE = Storage(gold=100, wood=100, stone=100)

    # Try with num-tasks=1000 and num-trucks=100
    parser = argparse.ArgumentParser(prog="race condition example")
    parser.add_argument("-n", "--num-tasks", type=int, required=True)
    parser.add_argument("-t", "--num-trucks", type=int, required=True)
    args = parser.parse_args()
    num_tasks = args.num_tasks
    num_trucks = args.num_trucks

    bots = [TruckBot() for i in range(num_trucks)]
    print("Using a lock:")
    do_work(bots, num_tasks)

    print("\nWithout a lock:")
    bots = [TruckBotWithoutLock() for i in range(num_trucks)]
    do_work(bots, num_tasks)
