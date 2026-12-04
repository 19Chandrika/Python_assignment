# 30. Set Matrix Zeroes
def setZeroes(matrix):
    rows = set()
    cols = set()
    m = len(matrix)
    n = len(matrix[0])

    # Find all zero positions
    for i in range(m):
        for j in range(n):
            if matrix[i][j] == 0:
                rows.add(i)
                cols.add(j)
    # Set entire rows and columns to zero
    for i in range(m):
        for j in range(n):
            if i in rows or j in cols:
                matrix[i][j] = 0
    return matrix
m, n = map(int, input().split())
matrix = []
for i in range(m):
    matrix.append(list(map(int, input().split())))
setZeroes(matrix)
for row in matrix:
    print(*row)