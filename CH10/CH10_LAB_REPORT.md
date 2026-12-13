# Lab Report — Chapter 10: Greedy Algorithms

## Test Results

```
Part 1: Scheduled classes
[('Art', 9.0, 10.0), ('Math', 10.0, 11.0), ('Music', 11.0, 12.0)]
Part 2: Greedy knapsack choice
[('stereo', 3000, 4)]
Part 2: Greedy knapsack value
3000
Part 2: Brute-force knapsack choice
[('laptop', 2000, 3), ('guitar', 1500, 1)]
Part 2: Brute-force knapsack value
3500
Part 2: Gap between brute force and greedy
500
Part 3: Stations chosen, in order
['kone', 'ktwo', 'kthree', 'kfive']
Part 3: Exact solver combinations to check for 5 stations
32
Part 3: Exact solver combinations to check for 20 stations
1048576
Part 3: Exact solver combinations to check for 100 stations
1267650600228229401496703205376

```

## Reflection Questions

1. **Explain the greedy strategy to someone who has never programmed.**
   If you were to use the greedy strategy to solve a problem like trying to schedule as many classes as possible in
   one classroom, you'd look at the list of classes, find the class that ends the earliest, and add it to the schedule.
   You would repeat this process until you've filled the schedule. At every step in solving the problem, you choose
   whichever option is most optimal at that step (like leaving as much space later on in the schedule to fit the most
   classes in). This sometimes leads to the best solution overall, as it does with the scheduling problem. But if you
   were to try to solve a sliding tile puzzle this way, at each step making the move that results in the minimum
   distance between the current state of the puzzle and the solution, you're unlikely to ever reach the solution!
   Getting a piece of the puzzle from where it is to where it should be often requires moving other pieces further
   away from where they belong, temporarily making the puzzle appear further from being solved.

2. **Greedy was perfect for scheduling and wrong for the knapsack. What changed about the problem?**
   With the scheduling problem, the locally optimal solution at each step is to schedule the class that ends soonest,
   leaving the maximum amount of time left for other classes. This leads to the globally optimal solution. With the
   knapsack problem, we're not simply trying to fit the maximum number of items in a bag with limited capacity, we're
   trying to maximize the value of the items in the bag. At each step, the optimal move is to pick the most valuable
   item, but if the item is large, this means we might miss a more optimal global solution where we fill that space
   with multiple smaller items whose combined value is greater than that of the large, most valuable item. What changed
   about the problem is that the locally optimal solution is no longer guaranteed to lead to the globally optimal solution.

3. **You already wrote a greedy algorithm in an earlier lab — building the Huffman tree in Chapter 7 repeatedly merges the two lowest-frequency nodes. Is that one exactly optimal, or an approximation?**
   The greedy algorithm used to build the Huffman tree leads to the optimal solution. The most frequently used
   character is guaranteed to have the shortest code, followed by the second most frequently used character, and so
   on, with the least frequently used character having the longest code. At each step, combining the lowest frequency
   nodes results in increasing the path length of the least frequently used characters (and guaranteeing a shorter
   path length for the most frequently used characters).
