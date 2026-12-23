# Value of the lowest set bit, e.g. 12 (1100) -> 4 (0100)
def get_rightmost_set_bit(num: int) -> int:
    return num & -num  # two's complement trick
