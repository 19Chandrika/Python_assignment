# 37. Spiral Matrix:  
# Given an m x n matrix, return all elements of the matrix in spiral order. 
def spiralOrder(matrix):
    result = []
    top = 0
    bottom = len(matrix) - 1
    left = 0
    right = len(matrix[0]) - 1

    while top <= bottom and left <= right:

        # 1. Traverse left to right
        for i in range(left, right + 1):
            result.append(matrix[top][i])
        top += 1

        # 2. Traverse top to bottom
        for i in range(top, bottom + 1):
            result.append(matrix[i][right])
        right -= 1

        # 3. Traverse right to left
        if top <= bottom:
            for i in range(right, left - 1, -1):
                result.append(matrix[bottom][i])
            bottom -= 1

        # 4. Traverse bottom to top
        if left <= right:
            for i in range(bottom, top - 1, -1):
                result.append(matrix[i][left])
            left += 1

    return result

m = int(input("Enter rows: "))
n = int(input("Enter columns: "))
matrix = []
for i in range(m):
    row = list(map(int, input().split()))
    matrix.append(row)

print(spiralOrder(matrix))