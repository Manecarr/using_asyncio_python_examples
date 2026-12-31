"""This example shows the modern practice of using the ``concurrent.futures`` for using threads in Python."""

from concurrent.futures import ThreadPoolExecutor, as_completed

MAX_WORKERS = 12


def worker(n: int) -> int:
    return n * 2


# Use submit to explictly submit each task. You have more control on each task.
print("Using `submit` method:")
with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
    futures = [executor.submit(worker, n) for n in range(30)]
    for idx, future in enumerate(as_completed(futures)):
        result = future.result()
        print(f"Thread {idx} received input {result // 2} and returned: {result}")

# Use map to automatically submit all tasks and wait until all tasks have completed.
# Results are returned in the same order as the inputs.
print("\nUsing `map` method:")
with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
    results = executor.map(worker, range(30))
    for idx, result in enumerate(results):
        print(f"Thread {idx} received input {result // 2} and returned: {result}")
