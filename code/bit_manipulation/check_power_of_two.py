# A power of two has exactly one bit set
def is_power_of_two(num: int) -> bool:
    return num > 0 and (num & (num - 1)) == 0  # FIXED: 0 is not one  # removes the lowest set bit
