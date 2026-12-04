# 21. Number of 1 Bits:
# Given a positive integer n, 
# write a function that returns the number of set bits in its binary representation (also known as the Hamming weight). 
def hammingWeight(n):
    count = 0
    while n:
        count += 1
        n = n & (n - 1)

    return count
n = int(input())
print(hammingWeight(n))