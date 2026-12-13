# Lab Report — Chapter 9: Dijkstra's Algorithm

## Test Results

```
=== Part 1: Book's Start/A/B/Finish graph ===
{'start': inf, 'a': 5, 'b': 2, 'finish': 6}
{'start': None, 'a': 'b', 'b': 'start', 'finish': 'a'}
['start', 'b', 'a', 'finish']
=== Part 2: Twin Peaks -> Golden Gate Bridge ===
BFS path (fewest hops):
['twin_peaks', 'a', 'b', 'golden_gate']
Dijkstra path (lowest cost):
['twin_peaks', 'c', 'd', 'e', 'golden_gate']
Dijkstra total cost:
12
=== Part 3: Negative-weight edge breaks Dijkstra ===
{'start': inf, 'a': 2, 'b': -8, 'finish': 6}
{'start': None, 'a': 'start', 'b': 'a', 'finish': 'b'}
['start', 'a', 'b', 'finish']

```

## Reflection Questions

1. **Explain Dijkstra's algorithm to someone who has never programmed.**
   Dijkstra's algorithm is a way to solve problems like finding the fastest route to drive from your starting place to your destination. Every street you could take has a different drive time, and you want to find the path that gets you from the start to the destination with the shortest total drive time. To do so, you start with the intersection it takes the least time to reach, and you add this drive time to the drive times of the streets leaving this intersection to find how long it will take to reach those intersections if you choose to go to this one first. You repeat this process until you've found the fastest way to get to each of the intersections, which will show you the fastest way to get to the finish.

2. **Why does the algorithm always pick the cheapest unprocessed node next, instead of going in order?**
   Picking the cheapest unprocessed node next ensures that there's no cheaper way to get to that node. You can be sure you've already optimized the path to this node. When you use this to calculate the total weight of the paths to the other nodes from this one, you know you're calculating the cheapest possible path to those nodes from this node.

3. **Where does the "cost" on an edge come from in real routing software, and how does changing what you measure change the answer without changing the algorithm?**
   The cost of an edge depends on what you're optimizing for. If a user wants the route that minimizes drive time, they will likely be given a different answer than if they want the route that minimizes the number of miles they have to drive. The same algorithm is used to find both answers, and changing what the solution should to optimize for means giving the algorithm different weights for each of the segments (drive time vs distance).