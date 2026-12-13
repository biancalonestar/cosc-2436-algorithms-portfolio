"""
Lab Exercise: Selection Sort
Course: Introduction to Algorithms
Reference: Grokking Algorithms, Chapter 2 -- Selection Sort
"""


def find_smallest(arr):
    """
    Return the INDEX of the smallest element in arr.
    """
    smallest_value = arr[0]
    smallest_index = 0

    for i in range(1, len(arr)):
        if arr[i] < smallest_value:
            smallest_value = arr[i]
            smallest_index = i

    return smallest_index


def selection_sort(arr):
    """
    Return a NEW list containing the elements of arr sorted from
    smallest to largest. The original list must NOT be modified.
    """
    arr_copy = arr[:]
    result = []

    while arr_copy:
        smallest_index = find_smallest(arr_copy)
        smallest_value = arr_copy.pop(smallest_index)
        result.append(smallest_value)

    return result


def rank_artists(plays):
    """
    plays: a dict mapping artist name -> play count

    Return a list of artist names ordered from MOST played to
    LEAST played.
    """
    artist_counts = list(plays.items())
    remaining = artist_counts[:]
    result = []

    while remaining:
        largest_index = 0
        largest_count = remaining[0][1]

        for i in range(1, len(remaining)):
            if remaining[i][1] > largest_count:
                largest_count = remaining[i][1]
                largest_index = i

        largest_pair = remaining.pop(largest_index)
        result.append(largest_pair[0])

    return result


if __name__ == "__main__":
    # ---- Part 1 tests: find_smallest ----
    print(find_smallest([5, 3, 6, 2, 10]))   # expected: 3
    print(find_smallest([1, 2, 3]))          # expected: 0
    print(find_smallest([7]))                # expected: 0

    # ---- Part 2 tests: selection_sort ----
    print(selection_sort([5, 3, 6, 2, 10]))  # expected: [2, 3, 5, 6, 10]
    print(selection_sort([]))                # expected: []
    print(selection_sort([4, 4, 1]))         # expected: [1, 4, 4]

    original = [9, 1, 5]
    selection_sort(original)
    print(original)                          # expected: [9, 1, 5] (unchanged!)

    # ---- Part 3 test: rank_artists ----
    plays = {
        "Radiohead": 156,
        "Kishore Kumar": 141,
        "The Black Keys": 35,
        "Neutral Milk Hotel": 94,
        "Beck": 88,
        "The Strokes": 61,
        "Wilco": 111,
    }
    print(rank_artists(plays))
    # expected: ['Radiohead', 'Kishore Kumar', 'Wilco', 'Neutral Milk Hotel',
    #            'Beck', 'The Strokes', 'The Black Keys']


# ---- Part 4: Analysis Questions ----
# 1. find_smallest takes O(n) time, and selection sort calls it n times.
#    What is the overall running time?
#    The overall running time will be the time for find_smallest, O(n),
#    multiplied by the number of times find_smallest is called. It's called
#    n times by selection sort, so that's O(n * n) = O(n^2).
#
# 2. On each pass, the copy shrinks: you check n elements, then n - 1,
#    then n - 2, and so on. On average you check about 1/2 * n elements
#    per pass. Why is the running time still written as O(n^2) rather
#    than O(1/2 * n^2)?
#    Constants aren't included in big O notation, because the point of big
#    O notation is to see how the runtime scales as the input size increases.
#    For example, when comparing an algorithm that's O(n) with one that's O(n^2), 
#    the effect of a constant is negligible.
#
# 3. Your implementation uses pop, which removes an element from the
#    middle of a list. Based on the array operation costs from Chapter 2,
#    what is the cost of that removal, and does it change the big O
#    running time of the sort?
#    Each time you remove an element from the middle of a list, the elements
#    after it have to be shifted over to fill the gap, costing O(n). This additional
#    O(n) cost for every time you find and remove the smallest element would mean
#    that instead of just calling find_smallest n times for n passes, you're calling
#    find_smallest and popping an element n times for n passes, which just adds a
#    constant. This doesn't affect big O notation.