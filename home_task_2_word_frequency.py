"""Home Task 2: Count word frequency with a hash table.

This script reads a sentence, splits it into words, and stores the count of
how many times each word appears.
"""

from __future__ import annotations


class WordFrequencyHashTable:
    """Simple hash table that maps words to their counts."""

    def __init__(self, size: int = 31) -> None:
        self.size = size
        self.table: list[list[tuple[str, int]]] = [[] for _ in range(size)]
        self.order: list[str] = []

    def _hash(self, word: str) -> int:
        """Return the bucket index for a word."""
        return hash(word) % self.size

    def add_word(self, word: str) -> None:
        """Increase the stored count for a word."""
        index = self._hash(word)
        bucket = self.table[index]

        for position, (existing_word, count) in enumerate(bucket):
            if existing_word == word:
                bucket[position] = (existing_word, count + 1)
                return

        bucket.append((word, 1))
        self.order.append(word)

    def to_dict(self) -> dict[str, int]:
        """Convert the hash table contents into a regular dictionary."""
        result: dict[str, int] = {}
        for word in self.order:
            index = self._hash(word)
            bucket = self.table[index]
            for existing_word, count in bucket:
                if existing_word == word:
                    result[word] = count
                    break
        return result


def count_words(text: str) -> dict[str, int]:
    """Count how many times each word appears in a string."""
    hash_table = WordFrequencyHashTable()
    words = text.lower().split()

    for word in words:
        hash_table.add_word(word)

    return hash_table.to_dict()


if __name__ == "__main__":
    sample_text = "apple banana apple orange banana apple"
    counts = count_words(sample_text)

    print("Input:")
    print(sample_text)
    print()
    print("Output:")
    print(counts)
