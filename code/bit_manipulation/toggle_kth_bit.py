# Flip bit k
def toggle_kth_bit(num: int, k: int) -> int:
    return num ^ (1 << k)  # XOR with the mask
