# 2. Find Palindromes in a Given Range 
# • You are given two integers m and n representing a range. 
# • Your task is to find and return all numbers within the range [m, n] that are palindromes. 
# • A number is a palindrome if it reads the same forward and backward. 
def find_palindromes(m, n):
    result = []

    for num in range(m, n + 1):
        if str(num) == str(num)[::-1]:
            result.append(num)

    return result

m = int(input("Enter m: "))
n = int(input("Enter n: "))

print(find_palindromes(m, n))