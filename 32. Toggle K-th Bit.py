# 32. Toggle K-th Bit:  XOR flips the selected bit.
def toggleKthBit(n, k):
    return n ^ (1 << k)
n=input("Enter number: ")
k=int(input("Enter k: "))
result = toggleKthBit(int(n), k)
print("Result after toggling k-th bit:", result)