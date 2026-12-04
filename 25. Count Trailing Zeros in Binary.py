# 25. Count Trailing Zeros in Binary: 
#  Trailing zeros are counted from the rightmost side until the first ‘1’ appears. 
def trailingZeros(n):
    if n == 0:
        return 0
    count = 0
    while (n & 1) == 0:
        count += 1
        n >>= 1
    return count
n = int(input())
print(trailingZeros(n))