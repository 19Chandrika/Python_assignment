# 15. Reverse Bits: Reverse bits of a given 32 bits signed integer.
def reverseBits(n):
    result = 0
    for i in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result