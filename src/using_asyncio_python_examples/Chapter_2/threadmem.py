"""This example demonstrates the memory overhead associated with creating threads.

In particular, each thread has its own stack, for which modern operating systems reserve a region of virtual address
space as the thread is created.

Therefore, starting a large number of threads will considerably increase the process virtual memory size (VMS); even
though the resident set size (RSS) will only by allocated by the OS on demand as they are accessed.
"""

import os
from datetime import UTC, datetime
from threading import Event, Thread
from time import sleep

import psutil


def monitor(pid: int, interval: int = 1) -> None:
    """Simple monitor utility that grabs memory and cpu usage.

    Essentially this function avoids running an external program like `top` in order to monitor resource utilization.
    """
    global stop_monitor

    process = psutil.Process(pid)

    # Initialize CPU measurement
    process.cpu_percent(interval=None)

    while not stop_monitor.is_set():
        stop_monitor.wait(interval)
        date_time = datetime.now(tz=UTC).strftime("%H:%M:%S")

        if stop_monitor.is_set():
            break

        cpu = process.cpu_percent(interval=None)
        memory = process.memory_info()

        rss_mb = memory.rss / 1024**2
        vms_mb = memory.vms / 1024**2
        # Will returns: sleep threads, monitor threads as well as the main Python thread
        num_threads = process.num_threads()

        print(
            f"Time: {date_time:>12} "
            f"| CPU: {cpu:>6.1f}% | RSS: {rss_mb:>8.1f} MB | VMS: {vms_mb:>8.1f} MB | Threads: {num_threads:>5d}"
        )


stop_monitor = Event()

# Start monitoring
pid = os.getpid()
monitor_thread = Thread(target=monitor, args=(pid, 5), daemon=True)
monitor_thread.start()

# Create and start the threads
threads = [Thread(target=sleep, args=(60,)) for i in range(10_000)]
for thread in threads:
    thread.start()

print(f"PID = {pid}")

# Wait for the threads to complete
for thread in threads:
    thread.join()

# Stop monitoring
stop_monitor.set()
monitor_thread.join()
