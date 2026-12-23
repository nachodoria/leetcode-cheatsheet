# Is bit k (counting from 0, on the right) set?
def test_kth_bit(num: int, k: int) -> bool:
    return num & (1 << k) != 0  # 1 << k is a mask with only bit k
