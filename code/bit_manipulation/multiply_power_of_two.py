# num * 2^k
def multiply_by_power_of_two(num: int, k: int) -> int:
    return num << k  # shift bits left
