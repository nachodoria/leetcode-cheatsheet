from typing import Any


class Array:
    def __init__(self, size: int) -> None:
        self.size = size
        self.data = [None] * size  # fixed number of empty slots

    def __getitem__(self, index: int) -> Any:
        return self.data[index]  # read by index, O(1)

    def __setitem__(self, index: int, value: Any) -> None:
        self.data[index] = value  # write by index, O(1)

    def __len__(self) -> int:
        return len(self.data)  # number of slots

    def __repr__(self) -> str:
        return repr(self.data)
