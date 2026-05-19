"""Home Task 1: Hash table with chaining.

This script demonstrates a hash table that uses linked lists to resolve
collisions instead of linear probing.
"""

from __future__ import annotations


class Node:
    """A node in the linked list used for chaining."""

    def __init__(self, key: int) -> None:
        self.key = key
        self.next: Node | None = None


class HashTable:
    """Hash table implementation that stores a linked list at each index."""

    def __init__(self, size: int = 5) -> None:
        self.size = size
        self.table: list[Node | None] = [None] * size

    def _hash(self, key: int) -> int:
        """Map a key to an array index."""
        return key % self.size

    def insert(self, key: int) -> None:
        """Insert a key into the hash table using chaining."""
        index = self._hash(key)
        new_node = Node(key)

        if self.table[index] is None:
            self.table[index] = new_node
            return

        current = self.table[index]
        while current.next is not None:
            if current.key == key:
                return
            current = current.next

        if current.key == key:
            return
        current.next = new_node

    def search(self, key: int) -> bool:
        """Return True if the key exists in the table."""
        index = self._hash(key)
        current = self.table[index]

        while current is not None:
            if current.key == key:
                return True
            current = current.next
        return False

    def delete(self, key: int) -> bool:
        """Remove a key from the table. Returns True when deletion succeeds."""
        index = self._hash(key)
        current = self.table[index]
        previous: Node | None = None

        while current is not None:
            if current.key == key:
                if previous is None:
                    self.table[index] = current.next
                else:
                    previous.next = current.next
                return True
            previous = current
            current = current.next

        return False

    def display(self) -> None:
        """Print the linked list chain stored at each index."""
        for index, node in enumerate(self.table):
            chain = []
            current = node
            while current is not None:
                chain.append(str(current.key))
                current = current.next
            print(f"Index {index}: {' -> '.join(chain) if chain else 'Empty'}")


if __name__ == "__main__":
    values = [10, 20, 15, 25]
    hash_table = HashTable(size=5)

    for value in values:
        hash_table.insert(value)

    print("After insertion:")
    hash_table.display()
    print()
    print("Search 15:", hash_table.search(15))
    print("Delete 20:", hash_table.delete(20))
    print("After deletion:")
    hash_table.display()
