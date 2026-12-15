
# AI-assisted (ChatGPT), checked by me

import random
import time

from algorithms import binary_search


def benchmark():
    sizes = [1_000, 10_000, 100_000, 1_000_000]
    rng = random.Random(42)

    print(
        f"{'N':>10} | {'List (s)':>12} | "
        f"{'Binary (s)':>12} | {'Set (s)':>12}"
    )
    print("-" * 55)

    for n in sizes:
        items = list(range(n))
        item_set = set(items)

        # Use the same 500 lookup values for all methods.
        queries = [rng.randrange(0, n * 2) for _ in range(500)]

        start = time.perf_counter()
        for x in queries:
            x in items
        list_time = time.perf_counter() - start

        start = time.perf_counter()
        for x in queries:
            binary_search(items, x)
        binary_time = time.perf_counter() - start

        start = time.perf_counter()
        for x in queries:
            x in item_set
        set_time = time.perf_counter() - start

        print(
            f"{n:>10} | {list_time:>12.6f} | "
            f"{binary_time:>12.6f} | {set_time:>12.6f}"
        )


if __name__ == "__main__":
    benchmark()
