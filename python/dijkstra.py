from __future__ import annotations

import heapq
from typing import Dict, List, Tuple, Optional


def dijkstra(
    graph: Dict[str, List[Tuple[str, int]]],
    start: str,
) -> Tuple[Dict[str, int], Dict[str, Optional[str]]]:
    """
    Dijkstra's shortest path algorithm (non-negative edge weights).

    Args:
        graph: Adjacency list where graph[u] = [(v, weight), ...]
        start: Starting node

    Returns:
        distances: dict mapping each node -> shortest distance from start
        previous: dict mapping each node -> previous node on the shortest path
    """
    # Initialize distances
    distances: Dict[str, int] = {node: float("inf") for node in graph}
    previous: Dict[str, Optional[str]] = {node: None for node in graph}

    # In case start is not explicitly present as a key
    if start not in distances:
        distances[start] = 0
        previous[start] = None

    distances[start] = 0

    # Min-heap of (distance, node)
    heap: List[Tuple[int, str]] = [(0, start)]

    while heap:
        current_dist, u = heapq.heappop(heap)

        # Skip outdated heap entries
        if current_dist > distances[u]:
            continue

        for v, w in graph.get(u, []):
            if w < 0:
                raise ValueError("Dijkstra's algorithm does not support negative weights")

            new_dist = current_dist + w
            if new_dist < distances.get(v, float("inf")):
                distances[v] = new_dist
                previous[v] = u
                heapq.heappush(heap, (new_dist, v))

    return distances, previous


def reconstruct_path(previous: Dict[str, Optional[str]], start: str, target: str) -> List[str]:
    """Reconstruct shortest path from start -> target using the 'previous' map."""
    path: List[str] = []
    cur: Optional[str] = target

    while cur is not None:
        path.append(cur)
        cur = previous.get(cur)

    path.reverse()

    # If the path doesn't start at 'start', then target was unreachable
    if not path or path[0] != start:
        return []

    return path


if __name__ == "__main__":
    # Example graph (adjacency list)
    graph_example = {
        "A": [("B", 4), ("C", 1)],
        "B": [("E", 4)],
        "C": [("B", 2), ("D", 4)],
        "D": [("E", 4)],
        "E": [],
    }

    start_node = "A"
    target_node = "E"

    dist, prev = dijkstra(graph_example, start_node)
    path = reconstruct_path(prev, start_node, target_node)

    print("Distances:", dist)
    print(f"Shortest path {start_node} -> {target_node}:", path)