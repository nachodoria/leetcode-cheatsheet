# num // 2^k
def divide_by_power_of_two(num: int, k: int) -> int:
    return num >> k  # shift bits right
