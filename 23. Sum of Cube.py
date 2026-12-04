# 23. Sum of Cubes in a Given Range You are given two integers a and b representing a range. 
# Your task is to compute the sum of cubes of all integers from a to b (inclusive). 
# Mathematically, you need to calculate: Constraints: 𝒂𝟑 +(𝒂+𝟏)𝟑+(𝒂+𝟐)𝟑+⋯+𝒃𝟑 
def sum_of_cubes(a, b):
    total = 0
    for num in range(a, b + 1):
        total += num ** 3
    return total
a, b = map(int, input().split())
print(sum_of_cubes(a, b))