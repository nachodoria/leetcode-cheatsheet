# Joke sort: shuffle until sorted. O(n * n!) on average
import random


def bogo_sort(arr: list) -> None:
    target = sorted(arr)  # what sorted looks like

    while arr != target:
        random.shuffle(arr)  # try a random order
