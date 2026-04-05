# Problem: Dijkstra's Algorithm
# Difficulty: Advanced
# Approach: Greedy + Priority Queue (Heap)
# Time Complexity: O((V + E) log V) with min-heap
# Space Complexity: O(V) for distances and priority queue
#
# Problem Statement:
# Find shortest path from source to all other nodes in a weighted graph.
# All edge weights must be non-negative.
# Example: Graph with nodes A,B,C,D and weighted edges
#     Source: A
#     Output: Shortest distances from A to all nodes

import heapq
from collections import defaultdict


class Graph:
    """Graph representation using adjacency list."""

    def __init__(self):
        self.graph = defaultdict(list)
        self.vertices = set()

    def add_edge(self, u, v, weight):
        """Add weighted edge to graph."""
        self.graph[u].append((v, weight))
        self.vertices.add(u)
        self.vertices.add(v)

    def dijkstra(self, source):
        """
        Dijkstra's algorithm using min-heap.
        Returns dictionary of shortest distances from source.
        """
        # Initialize distances with infinity
        distances = {vertex: float('inf') for vertex in self.vertices}
        distances[source] = 0

        # Priority queue: (distance, vertex)
        pq = [(0, source)]

        # Track visited vertices
        visited = set()

        while pq:
            current_dist, current_vertex = heapq.heappop(pq)

            # Skip if already visited
            if current_vertex in visited:
                continue

            visited.add(current_vertex)

            # Update distances of neighbors
            for neighbor, weight in self.graph[current_vertex]:
                distance = current_dist + weight

                # Found shorter path
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    heapq.heappush(pq, (distance, neighbor))

        return distances

    def dijkstra_with_path(self, source):
        """
        Dijkstra's algorithm that also returns the shortest path.
        """
        distances = {vertex: float('inf') for vertex in self.vertices}
        distances[source] = 0

        # Track parent of each vertex for path reconstruction
        parent = {vertex: None for vertex in self.vertices}

        pq = [(0, source)]
        visited = set()

        while pq:
            current_dist, current_vertex = heapq.heappop(pq)

            if current_vertex in visited:
                continue

            visited.add(current_vertex)

            for neighbor, weight in self.graph[current_vertex]:
                distance = current_dist + weight

                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    parent[neighbor] = current_vertex
                    heapq.heappush(pq, (distance, neighbor))

        return distances, parent

    def get_shortest_path(self, source, destination, parent):
        """Reconstruct shortest path from source to destination."""
        path = []
        current = destination

        while current is not None:
            path.append(current)
            current = parent[current]

        path.reverse()

        if path[0] != source:
            return []  # No path exists

        return path


def print_shortest_distances(distances, source):
    """Pretty print shortest distances."""
    print(f"\nShortest distances from {source}:")
    for vertex, dist in sorted(distances.items()):
        if dist == float('inf'):
            print(f"  {source} → {vertex}: No path")
        else:
            print(f"  {source} → {vertex}: {dist}")


def print_shortest_paths(distances, parent, source):
    """Print shortest paths and distances."""
    print(f"\nShortest paths from {source}:")
    for destination in sorted(distances.keys()):
        dist = distances[destination]
        if dist == float('inf'):
            print(f"  {source} → {destination}: No path")
        else:
            # Reconstruct path
            path = []
            current = destination
            while current is not None:
                path.append(current)
                current = parent[current]
            path.reverse()
            path_str = ' → '.join(str(p) for p in path)
            print(f"  {source} → {destination}: {path_str} (distance: {dist})")


# ---- Test Cases ----
if __name__ == "__main__":
    # Example 1: Simple Graph
    print("=" * 60)
    print("Example 1: Simple Weighted Graph")
    print("=" * 60)

    g1 = Graph()
    edges = [
        ('A', 'B', 4),
        ('A', 'C', 2),
        ('B', 'C', 1),
        ('B', 'D', 5),
        ('C', 'D', 8),
        ('C', 'E', 10),
        ('D', 'E', 2),
    ]

    for u, v, w in edges:
        g1.add_edge(u, v, w)

    distances = g1.dijkstra('A')
    print_shortest_distances(distances, 'A')

    # Example 2: With Path Reconstruction
    print("\n" + "=" * 60)
    print("Example 2: With Shortest Path Reconstruction")
    print("=" * 60)

    distances, parent = g1.dijkstra_with_path('A')
    print_shortest_paths(distances, parent, 'A')

    # Example 3: Different Graph
    print("\n" + "=" * 60)
    print("Example 3: Another Graph")
    print("=" * 60)

    g2 = Graph()
    edges2 = [
        (0, 1, 4),
        (0, 2, 2),
        (1, 2, 1),
        (1, 3, 5),
        (2, 3, 8),
        (2, 4, 10),
        (3, 4, 2),
    ]

    for u, v, w in edges2:
        g2.add_edge(u, v, w)

    distances2, parent2 = g2.dijkstra_with_path(0)
    print_shortest_paths(distances2, parent2, 0)

    # Example 4: Disconnected Graph
    print("\n" + "=" * 60)
    print("Example 4: Disconnected Graph")
    print("=" * 60)

    g3 = Graph()
    g3.add_edge('A', 'B', 1)
    g3.add_edge('C', 'D', 2)

    distances3 = g3.dijkstra('A')
    print_shortest_distances(distances3, 'A')
