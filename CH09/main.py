"""
Lab: "Cheapest Route" -- Weighted Graphs and Dijkstra's Algorithm
"""
from collections import deque

INFINITY = float("inf")


# ---------------------------------------------------------------------------
# PART 1: Weighted graphs and Dijkstra's algorithm
# ---------------------------------------------------------------------------

def find_lowest_cost_node(costs, processed):
    """
    Greedy selection step: among all nodes NOT already in `processed`,
    return the node with the smallest current cost. Return None if there
    are no more unprocessed nodes with a finite cost.
    """
    lowest_cost = INFINITY
    lowest_cost_node = None

    for node, cost in costs.items():
        if node not in processed and cost < lowest_cost:
            lowest_cost = cost
            lowest_cost_node = node

    return lowest_cost_node


def dijkstra(graph, start, finish):
    """
    Run Dijkstra's algorithm on a weighted graph represented as a
    dict-of-dicts, e.g. graph["start"] = {"a": 6, "b": 2}.

    Returns a tuple (costs, parents).
    """
    costs = {}
    parents = {}

    for node in graph:
        costs[node] = INFINITY
        parents[node] = None

    for neighbor, weight in graph[start].items():
        costs[neighbor] = weight
        parents[neighbor] = start

    processed = []
    node = find_lowest_cost_node(costs, processed)

    while node is not None:
        cost = costs[node]
        neighbors = graph[node]
        for neighbor, weight in neighbors.items():
            new_cost = cost + weight
            if new_cost < costs[neighbor]:
                costs[neighbor] = new_cost
                parents[neighbor] = node
        # `processed` is required because Dijkstra's algorithm is greedy:
        # once a node is processed we are declaring "this is the final,
        # cheapest way to reach it." Without this list, the same
        # already-finalized node could be picked again forever (its cost
        # never grows on its own), so the loop would never terminate and
        # we'd redo the same relaxations infinitely instead of making
        # progress toward unprocessed nodes.
        processed.append(node)
        node = find_lowest_cost_node(costs, processed)

    return costs, parents


def build_path(parents, start, finish):
    """
    Walk the parents table backwards from `finish` to `start`, then
    reverse the result so it reads start -> ... -> finish.
    """
    path = []
    node = finish
    while node is not None:
        path.append(node)
        node = parents.get(node)
    path.reverse()
    return path


# Book's warm-up graph: Start / A / B / Finish (dict-of-dicts)
book_graph = {}
book_graph["start"] = {"a": 6, "b": 2}
book_graph["a"] = {"finish": 1}
book_graph["b"] = {"a": 3, "finish": 5}
book_graph["finish"] = {}


# ---------------------------------------------------------------------------
# PART 2: Fewest hops vs. lowest cost (Twin Peaks -> Golden Gate Bridge)
# ---------------------------------------------------------------------------

def bfs_shortest_path(graph, start, finish):
    """
    Provided from Chapter 6: breadth-first search finds the path with the
    FEWEST EDGES (hops) on an unweighted graph (dict-of-lists).
    """
    queue = deque([start])
    visited = set([start])
    parents = {start: None}

    while queue:
        node = queue.popleft()
        if node == finish:
            break
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                parents[neighbor] = node
                queue.append(neighbor)

    path = []
    node = finish
    while node is not None:
        path.append(node)
        node = parents.get(node)
    path.reverse()
    return path


sf_unweighted = {
    "twin_peaks": ["a", "c"],
    "a": ["b"],
    "b": ["golden_gate"],
    "c": ["d"],
    "d": ["e"],
    "e": ["golden_gate"],
    "golden_gate": [],
}

sf_weighted = {
    "twin_peaks": {"a": 10, "c": 3},
    "a": {"b": 10},
    "b": {"golden_gate": 10},
    "c": {"d": 3},
    "d": {"e": 3},
    "e": {"golden_gate": 3},
    "golden_gate": {},
}


# ---------------------------------------------------------------------------
# PART 3: Break Dijkstra's algorithm on purpose (negative-weight edge)
# ---------------------------------------------------------------------------

# Trade graph with a negative-weight edge (a -> b costs -10).
# The TRUE cheapest route start -> a -> b -> finish costs 2 + (-10) + 5 = -3,
# but Dijkstra's algorithm will mark "b" as processed too early (via the
# direct start -> b edge, cost 1) and never reconsider it once the cheaper
# path through "a" is discovered.
negative_graph = {
    "start": {"b": 1, "a": 2},
    "a": {"b": -10, "finish": 100},
    "b": {"finish": 5},
    "finish": {},
}


def main():
    print("=== Part 1: Book's Start/A/B/Finish graph ===")
    costs, parents = dijkstra(book_graph, "start", "finish")
    print(costs)
    print(parents)
    path = build_path(parents, "start", "finish")
    print(path)

    print("=== Part 2: Twin Peaks -> Golden Gate Bridge ===")
    bfs_path = bfs_shortest_path(sf_unweighted, "twin_peaks", "golden_gate")
    print("BFS path (fewest hops):")
    print(bfs_path)

    sf_costs, sf_parents = dijkstra(sf_weighted, "twin_peaks", "golden_gate")
    dijkstra_path = build_path(sf_parents, "twin_peaks", "golden_gate")
    print("Dijkstra path (lowest cost):")
    print(dijkstra_path)
    print("Dijkstra total cost:")
    print(sf_costs.get("golden_gate"))

    # TODO: In a comment (or a print statement), explain in your own words
    #       what BFS thinks "shortest" means versus what Dijkstra thinks
    #       "shortest" means, based on the two results printed above.

    print("=== Part 3: Negative-weight edge breaks Dijkstra ===")
    neg_costs, neg_parents = dijkstra(negative_graph, "start", "finish")
    print(neg_costs)
    print(neg_parents)
    neg_path = build_path(neg_parents, "start", "finish")
    print(neg_path)

    # TODO: Hand-trace the algorithm on `negative_graph`. Identify which
    #       node got marked "processed" too early, and write 2-3 sentences
    #       (as a comment here) explaining the assumption that broke:
    #       once Dijkstra finalizes a node it never reconsiders it, and a
    #       negative edge means a cheaper route can still appear later.
    #       Also name the algorithm (Bellman-Ford) that handles this case.

    # TODO: Reflection -- in a comment, answer: where does the "cost" on
    #       an edge come from in real routing software (travel time,
    #       tolls, elevation, data-transfer latency, etc.), and how does
    #       changing what you measure change the answer without changing
    #       a single line of the algorithm?


if __name__ == "__main__":
    main()
