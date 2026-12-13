"""
Lab: "Write It Down Once" -- Dynamic Programming
"""


# ---------------------------------------------------------------------------
# Part 1: Measure the waste
# ---------------------------------------------------------------------------

def naive_knapsack(items, capacity, index, counter):
    """
    Naive recursive 0/1 knapsack: at each item, either take it or don't,
    and return the best value achievable from items[index:] given the
    remaining capacity.

    items: list of (weight, value) tuples
    capacity: remaining capacity (int)
    index: index of the current item being considered
    counter: a one-element list, e.g. [0], used to count every call
             made to this function (increment counter[0] each call)

    Returns: best value achievable (int)
    """
    counter[0] = counter[0] + 1

    # base case: no items or capacity remaining
    if capacity <= 0 or index >= len(items):
        return 0

    item_weight = items[index][0]
    if item_weight <= capacity: # item fits in bag, decide whether to add
        value_with_item = items[index][1] + naive_knapsack(items, capacity - item_weight, index + 1, counter)
        value_without_item = naive_knapsack(items, capacity, index + 1, counter)
        if value_with_item >= value_without_item:
            best_value = value_with_item
        else:
            best_value = value_without_item
        # if counter[0] == 332408:
        #         print("best", best_value)
        return best_value
    else: # item doesn't fit, check next item
        return naive_knapsack(items, capacity, index + 1, counter)


# ---------------------------------------------------------------------------
# Part 2: Fill the grid instead
# ---------------------------------------------------------------------------

def dp_knapsack(items, capacity):
    """
    Bottom-up dynamic programming knapsack.

    Build a grid with one row per item (plus a row 0 for "no items yet")
    and one column per capacity value from 0 to capacity.

    # grid[i][j] is the jth element in the ith row. grid is a 2D array, which is
    # a list of lists. Each of the lists is a row, and each row contains the values
    # for each corresponding column. So grid[i][j] corresponds to the space in the
    # grid that's in row i and column j.

    Returns: (grid, best_value) where grid is a list of lists and
             best_value is the value in the bottom-right cell.
    """
    rows = len(items) + 1
    cols = capacity + 1
    
    grid = [[0 for j in range(cols)] for i in range(rows)]
    
    for i in range(1,rows):
        for j in range(1,cols):
            with_item = 0
            item_weight = items[i-1][0]
            if item_weight <= j: # item fits in bag
                space_remaining = j - item_weight
                with_item = items[i-1][1] + grid[i-1][space_remaining]
    
            grid[i][j] = max(with_item, grid[i-1][j])
    
    best_value = grid[rows-1][cols-1]
    return grid, best_value


def print_grid(grid):
    """
    Print the grid in a readable, row-by-row format so students can
    actually look at the values that were computed.
    """
    for row_index, row in enumerate(grid):
        print("row {}: {}".format(row_index, row))


# ---------------------------------------------------------------------------
# Part 3: Point the same technique somewhere else
# ---------------------------------------------------------------------------

def longest_common_substring(a, b):
    """
    Return the longest common SUBSTRING of a and b (letters must be
    consecutive in both strings).

    Build a grid where grid[i][j] is 0 on a mismatch between a[i-1] anxd
    b[j-1], and grid[i-1][j-1] + 1 on a match. Track the largest value
    seen anywhere in the grid and the substring that produced it.
    """

    rows = len(a) + 1
    cols = len(b) + 1

    grid = [[0 for j in range(cols)] for i in range(rows)]

    longest_length = 0
    longest_indices = (0,0)
    longest_substring_reverse = ""

    for i in range(1,rows):
        for j in range(1,cols):
            char_a = a[i-1]
            char_b = b[j-1]
            if char_a == char_b:
                value = grid[i-1][j-1] + 1
                grid[i][j] = value
                if value > longest_length:
                    longest_length = value
                    longest_indices = (i,j)

    for x in range(longest_length):
        longest_substring_reverse = longest_substring_reverse + str(a[longest_indices[0]-1-x])

    longest_substring = longest_substring_reverse[::-1]
    
    return longest_substring


def longest_common_subsequence(a, b):
    """
    Return the longest common SUBSEQUENCE of a and b (letters do NOT need
    to be consecutive, just in the same relative order).

    Same grid shape as longest_common_substring, but a different rule:
    on a match, grid[i][j] = grid[i-1][j-1] + 1; on a mismatch,
    grid[i][j] = max(grid[i-1][j], grid[i][j-1]).
    """
    rows = len(a) + 1
    cols = len(b) + 1
   
    grid = [[0 for j in range(cols)] for i in range(rows)]
   
    for i in range(1,rows):
        for j in range(1,cols):
            char_a = a[i-1]
            char_b = b[j-1]
            if char_a == char_b:
                value = grid[i-1][j-1] + 1
                grid[i][j] = value
            else:
                value = max(grid[i-1][j], grid[i][j-1])
                grid[i][j] = value

    i = len(a)
    j = len(b)
    longest_subsequence_reversed = ""

    while i > 0 and j > 0:
        char_a = a[i-1]
        char_b = b[j-1]
        if char_a == char_b:
            longest_subsequence_reversed = longest_subsequence_reversed + char_a
            i = i - 1
            j = j - 1
        else:
            if grid[i-1][j] >= grid[i][j-1]:
                i = i-1
            else:
                j = j-1

    longest_subsequence = longest_subsequence_reversed[::-1]
    return longest_subsequence


# ---------------------------------------------------------------------------
# Entry point -- hardcoded, deterministic scaffolding
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    # 20 hardcoded (weight, value) items. Naive recursion is capped at the
    # first 18 of these to stay inside the autograder's time budget.
    items = [
        (2, 3), (3, 4), (4, 5), (5, 6), (9, 10),
        (1, 1), (6, 7), (7, 8), (8, 9), (10, 11),
        (2, 2), (3, 3), (4, 4), (5, 5), (6, 6),
        (7, 7), (8, 8), (9, 9), (10, 10), (1, 2),
    ]
    capacity = 50
    # capacity = 10

    print("Part 1: Measure the waste")

    # Run the naive recursion on growing subsets of items: 3, 10, 18.
    # (Not 20 -- 18 keeps 2**n calls around half a million, well inside
    # the 15-second test budget; 20+ would risk blowing it.)
    for n in [3, 10, 18]:
        subset = items[:n]
        counter = [0]
        naive_knapsack(subset, capacity, 0, counter)
        print(n)
        print(counter[0])

  
    print("The growth pattern is roughly 2**n, meaning that every time an item is added, call count roughly doubles.")

    print("Part 2: Fill the grid instead")

    # Use the same 18-item slice for a fair naive-vs-DP comparison.
    comparison_items = items[:18]
    comparison_counter = [0]
    naive_knapsack(comparison_items, capacity, 0, comparison_counter)

    grid, best_value = dp_knapsack(comparison_items, capacity)
    print_grid(grid)
    print(best_value)

    num_cells = (len(comparison_items) + 1) * (capacity + 1)
    print(comparison_counter[0])
    print(num_cells)

    print("Part 3: Point the same technique somewhere else")

    # The book's example pair, plus one more to show the substring vs
    # subsequence disagreement.
    word_a = "hish"
    word_b = "fish"
    word_c = "vista"

    substring_ab = longest_common_substring(word_a, word_b)
    subsequence_ab = longest_common_subsequence(word_a, word_b)
    print(substring_ab)
    print(subsequence_ab)

    substring_ac = longest_common_substring(word_a, word_c)
    subsequence_ac = longest_common_subsequence(word_a, word_c)
    print(substring_ac)
    print(subsequence_ac)

  
    print("The substring and subsequence are different because substrings only include consecutive matching letters, whereas subsequences include all letters that are in common in the same order.")

    # -----------------------------------------------------------------
    # Reflection (answer in comments, no code required):
    #
    # 1. What has to be true about a problem for the grid/DP approach to
    #    work at all? 
    #    The problem has to be made up of smaller subproblems that don't depend 
    #    on each other, so each subproblem can be computed once and reused.
    # 
    #
    # 2. Name a real tool you've used that is built on this same idea
    #    (e.g. spell-check suggestions, `git diff`, DNA sequence
    #    alignment). Why does it need a DP-style grid?
    #    There are lots of tools that are built on the same idea, including
    #    the plagiarism checkers that run when you submit an essay to a class.
    #    These need a DP-style grid, because the goal is to find subsequences
    #    in common between students' work and existing writing. Without looking at
    #    smaller subproblems to find commonalities on that level, it would be very
    #    difficult to assess how much of the essay is the same as another piece of writing,
    #    since the student's changes could misalign their essay from the original in any number of ways.
    # -----------------------------------------------------------------