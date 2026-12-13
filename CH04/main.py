"""
Pivot Points -- Building and Benchmarking Quicksort
Chapter 4: Divide and Conquer
"""

import time
import random

# ---------------------------------------------------------------------------
# PART 1: Divide & Conquer warm-ups
# ---------------------------------------------------------------------------

def recursive_sum(arr):
    """
    Recursively sum the elements of arr.
    """
    if not arr:
        return 0
    else:
        return arr[0] + recursive_sum(arr[1:])

def recursive_count(arr):
    """
    Recursively count the number of elements in arr.
    """
    if arr:
        return 1 + recursive_count(arr[1:])
    else:
        return 0

def recursive_max(arr):
    """
    Recursively find the maximum value in arr.
    """
    if not arr:
        return None
    if len(arr) == 1:
        return arr[0]
    else:
        max_of_sub_arr = recursive_max(arr[1:])
        if arr[0] >= max_of_sub_arr:
            return arr[0]
        else:
            return max_of_sub_arr

def binary_search_recursive(arr, target):
    """
    Recursively search for target in a SORTED list arr.
    Return the index of target if found, else -1.
    """
    middle_index = len(arr) // 2

    if not arr:
        return -1

    if arr[middle_index] == target:
        return middle_index
    elif arr[middle_index] > target:\
        return binary_search_recursive(arr[:middle_index], target)
    else:
        result = binary_search_recursive(arr[middle_index + 1:], target)
        if result == -1:
            return result
        return middle_index + 1 + result

# ---------------------------------------------------------------------------
# PART 2: Quicksort
# ---------------------------------------------------------------------------

def quicksort(array, pivot_strategy="first"):
    """
    Sort array using the quicksort divide-and-conquer algorithm.
    Return a NEW list. Do not modify the caller's list.

    pivot_strategy: one of "first", "random", "middle"
        "first"  -- standard tier: pivot index 0
        "random" -- stretch tier: random.randrange(len(array))
        "middle" -- stretch tier: len(array) // 2
    Any other value must raise ValueError.

    Base case: array length < 2
    Recursive case: pick pivot, partition into less/greater_or_equal, recurse, concatenate
    """

    if len(array) < 2:
            return array

    if pivot_strategy == "first":
        pivot_index = 0
    elif pivot_strategy == "random":
        pivot_index = random.randrange(len(array))
    elif pivot_strategy == "middle":
        pivot_index = len(array) // 2
    else:
        raise ValueError

    rest = array.copy()
    pivot = array[pivot_index]
    rest.pop(pivot_index)           

    less = [i for i in rest if i < pivot]
    greater_or_equal = [i for i in rest if i >= pivot]

    return quicksort(less, pivot_strategy) + [pivot] + quicksort(greater_or_equal, pivot_strategy)

# ---------------------------------------------------------------------------
# PART 3: Empirical worst-case vs. average-case investigation
# ---------------------------------------------------------------------------

def measure_time(arr, pivot_strategy):
    start = time.perf_counter()

    try:
        result = quicksort(list(arr), pivot_strategy)
    except RecursionError:
        return None

    elapsed = time.perf_counter() - start

    # Confirm that Quicksort produced the correct result.
    if result != sorted(arr):
        raise RuntimeError("Quicksort produced an incorrect result")

    return elapsed


def run_benchmark(unsorted_list, sorted_list, reverse_sorted_list):
    input_shapes = {
        "unsorted": unsorted_list,
        "sorted": sorted_list,
        "reverse sorted": reverse_sorted_list,
    }

    pivot_strategies = ["first", "random"]

    print(f"{'shape':<18}{'strategy':<12}{'result':<18}")
    print("-" * 48)

    for shape_name, data in input_shapes.items():
        for strategy in pivot_strategies:
            elapsed = measure_time(data, strategy)

            if elapsed is None:
                result_text = "RecursionError"
            else:
                result_text = f"{elapsed:.6f} s"

            print(
                f"{shape_name:<18}"
                f"{strategy:<12}"
                f"{result_text:<18}"
            )

# ---------------------------------------------------------------------------
# Entry point -- this scaffolding is already written for you. Do not change the
# function name, the data it builds, or the guard below.
# ---------------------------------------------------------------------------

def main():
    # Seeded so the random pivot and the shuffled list are reproducible for
    # everyone in the class.
    random.seed(42)

    sample_numbers = [4, 7, 1, 9, 3, 8, 2, 6, 5, 10, 0, -3]

    print("Part 1: Divide & Conquer warm-ups")
    print("recursive_sum:", recursive_sum(sample_numbers))
    print("recursive_count:", recursive_count(sample_numbers))
    print("recursive_max:", recursive_max(sample_numbers))

    sorted_sample = sorted(sample_numbers)

    print(
        "binary_search_recursive (target=8):",
        binary_search_recursive(sorted_sample, 8),
    )
    print(
        "binary_search_recursive (target=99):",
        binary_search_recursive(sorted_sample, 99),
    )

    print("\nPart 2: Quicksort")
    print("first pivot:", quicksort(sample_numbers, "first"))
    print("random pivot:", quicksort(sample_numbers, "random"))
    print("middle pivot:", quicksort(sample_numbers, "middle"))

    print("\nPart 3: Benchmark")

    # All three shapes hold the SAME values in different orders, so any timing
    # difference comes from the ordering and the pivot rule -- nothing else.
    n = 1000

    sorted_list = list(range(n))
    reverse_sorted_list = list(reversed(sorted_list))
    unsorted_list = sorted_list.copy()
    random.shuffle(unsorted_list)

    run_benchmark(
        unsorted_list,
        sorted_list,
        reverse_sorted_list,
    )


if __name__ == "__main__":
    main()