# Number of 1s in binary, e.g. 13 (1101) -> 3
def count_set_bits(num: int) -> int:
    return bin(num).count('1')  # count the 1s in the binary string
