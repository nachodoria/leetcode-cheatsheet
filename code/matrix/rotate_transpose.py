# Transpose, or rotate by 90 degrees
def fn(matrix: list[list[int]]):
    r = len(matrix)
    c = len(matrix[0])

    transpose_tuple = zip(*matrix)  # zip(*matrix) groups the columns
    transpose = [list(row) for row in transpose_tuple]  # rows become columns
    # reverse row order = 90 degrees counterclockwise
    rotate_left = transpose[::-1]
    # reverse each row = 90 degrees clockwise
    rotate_right = [row[::-1] for row in transpose]
