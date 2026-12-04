# 6. Reverse Integer: Given a signed 32-bit integer x, return x with its digits reversed. 
# If reversing x causes the value to go outside the signed 32-bit integer range [-231, 231 - 1], then return 0. 
# Assume the environment does not allow you to store 64-bit integers (signed or unsigned). 
# Constraints: 
# • -231 <= x <= 231 - 1 
def reverse_integer(x):
    INT_MIN = -2**31
    INT_MAX = 2**31 - 1

    sign = -1 if x < 0 else 1
    x = abs(x)
    reversed_num = int(str(x)[::-1])
    reversed_num = reversed_num * sign

    if reversed_num < INT_MIN or reversed_num > INT_MAX:
        return 0

    return reversed_num

x = int(input("Enter an integer: "))
print("Reversed integer:", reverse_integer(x))