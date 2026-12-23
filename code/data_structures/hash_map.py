# Simplified: no collision handling, so keys in the same bucket overwrite
from typing import Any


class HashMap:
    def __init__(self) -> None:
        self.size = 100000  # number of buckets
        self.bucket = [None] * self.size

    def _hash(self, key: int) -> int:
        return hash(key) % self.size  # turn the key into a bucket index

    def __setitem__(self, key: int, value: Any) -> None:
        self.bucket[self._hash(key)] = value  # insert or update, O(1)

    def __getitem__(self, key: int) -> Any:
        # lookup, O(1). Missing keys give None
        return self.bucket[self._hash(key)]

    def __delitem__(self, key: int) -> None:
        self.bucket[self._hash(key)] = None  # delete, O(1)
