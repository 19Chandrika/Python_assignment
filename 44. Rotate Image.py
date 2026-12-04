# 44. Rotate Image
def rotate(matrix):
    n = len(matrix)

    # Step 1: Transpose the matrix
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    # Step 2: Reverse each row
    for row in matrix:
        row.reverse()

    return matrix

n = int(input("Enter matrix size: "))
matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)
rotate(matrix)
print("Rotated Matrix:")
for row in matrix:
    print(*row)