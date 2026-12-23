# Read both diagonals of a matrix
def fn(matrix: list[list[int]]):
    r = len(matrix)  # rows
    c = len(matrix[0])  # columns

    # top-left to bottom-right
    main_diagonal = [matrix[i][i] for i in range(min(r, c))]
    # ~i means -i-1: top-right to bottom-left
    anti_diagonal = [matrix[i][~i] for i in range(min(r, c))]
