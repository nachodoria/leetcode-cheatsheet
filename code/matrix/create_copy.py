# Make a new r x c grid, or copy one
def fn(matrix: list[list[int]]):
    r = len(matrix)  # rows
    c = len(matrix[0])  # columns

    # all zeros (never use [[0] * c] * r)
    create_matrix = [[0 for _ in range(c)] for _ in range(r)]
    copy_matrix = [row[:] for row in matrix]  # copy each row
