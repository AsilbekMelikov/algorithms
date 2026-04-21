from math import isqrt
import multiprocessing
import threading
import time


def is_prime(num: int) -> int:

    if num == 2:
        return True

    if num < 2:
        return False

    if num % 2 == 0:
        return False

    sqrt = isqrt(num)

    for i in range(3, sqrt + 1, 2):
        if num % i == 0:
            return False

    return True


def count_primes_in_range(start, end):
    count = 0
    for i in range(start, end):
        if is_prime(i):
            count += 1

    return count


def count_primes_single_threaded(start, end):
    return count_primes_in_range(start, end)


def count_primes_multi_threaded(start, end, num_threads):
    range_size = end - start
    chunk_size = range_size // num_threads

    results = [0] * num_threads
    threads: list[threading.Thread] = []

    def worker(thread_id, thread_start, thread_end):
        results[thread_id] = count_primes_in_range(thread_start, thread_end)

    for i in range(num_threads):
        thread_start = start + (i * chunk_size)
        thread_end = end if i == num_threads - 1 else thread_start + chunk_size

        thread = threading.Thread(target=worker, args=(i, thread_start, thread_end))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    return sum(results)


def count_primes_multiprocessing(start, end, num_processes):
    chunk_size = (end - start) // num_processes

    ranges = []

    for i in range(num_processes):
        range_start = start + (i * chunk_size)
        range_end = range_start + chunk_size

        ranges.append((range_start, range_end))

    with multiprocessing.Pool(processes=num_processes) as pool:
        results = pool.starmap(count_primes_in_range, ranges)

    return sum(results)


def main():
    start = 1_000_000
    end = 3_500_000
    count_threads = 5
    count_processes = 5

    print(f"Counting primes from {start} to {end}")

    print("Running the single-threaded version...")

    start_time = time.time()
    count_single = count_primes_single_threaded(start, end)
    duration_single = time.time() - start_time

    print(f"Found {count_single} primes in the single threaded version")
    print(f"Time taken for the single threaded version: {duration_single:.3f} seconds")

    print("=" * 100)

    print("Running the multe-threaded version...")

    start_time = time.time()
    count_multi = count_primes_multi_threaded(start, end, count_threads)
    duration_multi = time.time() - start_time

    print(f"Found {count_multi} primes in the multi threaded version")
    print(f"Time taken for the multi threaded version: {duration_multi:.3f} seconds")

    print("=" * 100)

    print("Running the multi-processings version...")

    start_time = time.time()
    count_multi = count_primes_multiprocessing(start, end, count_processes)
    duration_processes = time.time() - start_time

    print(f"Found {count_multi} primes in the multi-processings version")
    print(
        f"Time taken for the multi processings version: {duration_processes:.3f} seconds"
    )


if __name__ == "__main__":
    main()
