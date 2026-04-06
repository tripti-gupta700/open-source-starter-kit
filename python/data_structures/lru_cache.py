from __future__ import annotations


class _Node:
    """Doubly-linked list node used by LRUCache."""
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self.prev: _Node | None = None
        self.next: _Node | None = None


class LRUCache:
    """
    LRU (Least Recently Used) Cache implementation with O(1) get/put.

    Data structures:
    - dict: key -> node lookup in O(1)
    - doubly linked list: keeps most-recently-used at the front
    """

    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("capacity must be > 0")

        self.capacity = capacity
        self._map: dict[int, _Node] = {}

        # Sentinel head/tail nodes (dummy nodes) to simplify edge cases.
        self._head = _Node(-1, -1)  # Most-recently-used is right after head
        self._tail = _Node(-1, -1)  # Least-recently-used is right before tail
        self._head.next = self._tail
        self._tail.prev = self._head

    def _remove(self, node: _Node) -> None:
        """Remove an existing node from the linked list."""
        prev_node = node.prev
        next_node = node.next
        if prev_node is None or next_node is None:
            return
        prev_node.next = next_node
        next_node.prev = prev_node
        node.prev = None
        node.next = None

    def _add_to_front(self, node: _Node) -> None:
        """Add node right after head (mark as most-recently-used)."""
        first = self._head.next
        node.prev = self._head
        node.next = first
        self._head.next = node
        if first is not None:
            first.prev = node

    def get(self, key: int) -> int:
        """
        Return value if key exists, otherwise -1.
        Marks key as most-recently-used.
        """
        node = self._map.get(key)
        if node is None:
            return -1

        # Move to front (MRU)
        self._remove(node)
        self._add_to_front(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        """
        Insert/update key with value.
        If over capacity, evict least-recently-used item.
        """
        node = self._map.get(key)
        if node is not None:
            # Update and move to front
            node.value = value
            self._remove(node)
            self._add_to_front(node)
            return

        # Insert new
        new_node = _Node(key, value)
        self._map[key] = new_node
        self._add_to_front(new_node)

        # Evict if needed (remove LRU: node before tail)
        if len(self._map) > self.capacity:
            lru = self._tail.prev
            if lru is not None and lru is not self._head:
                self._remove(lru)
                self._map.pop(lru.key, None)


if __name__ == "__main__":
    # Quick demo
    cache = LRUCache(2)
    cache.put(1, 10)
    cache.put(2, 20)
    print(cache.get(1))  # 10
    cache.put(3, 30)     # evicts key 2
    print(cache.get(2))  # -1
    cache.put(4, 40)     # evicts key 1
    print(cache.get(1))  # -1
    print(cache.get(3))  # 30
    print(cache.get(4))  # 40