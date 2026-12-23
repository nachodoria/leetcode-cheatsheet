# Turn bit k off
def clear_kth_bit(num: int, k: int) -> int:
    return num & ~(1 << k)  # AND with the inverted mask
