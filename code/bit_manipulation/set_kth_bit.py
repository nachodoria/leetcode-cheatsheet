# Turn bit k on
def set_kth_bit(num: int, k: int) -> int:
    return num | (1 << k)  # OR with the mask
