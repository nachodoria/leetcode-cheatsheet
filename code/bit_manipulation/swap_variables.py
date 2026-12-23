# XOR swap without a temp variable (in Python: a, b = b, a)
def swap_variables(num1: int, num2: int) -> tuple:
    num1 ^= num2  # num1 holds both values mixed
    num2 ^= num1  # num2 becomes the old num1
    num1 ^= num2  # num1 becomes the old num2
    return num1, num2
