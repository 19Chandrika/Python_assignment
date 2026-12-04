# 9. Palindromic Substrings with Pattern Listing 
def count_palindromes(s):
    n = len(s)
    count = 0
    result = []

    def expand(left, right):
        nonlocal count

        while left >= 0 and right < n and s[left] == s[right]:
            palindrome = s[left:right + 1]

            result.append(palindrome)
            count += 1

            left -= 1
            right += 1

    for i in range(n):
        # Odd-length palindromes
        expand(i, i)

        # Even-length palindromes
        expand(i, i + 1)

    return count, result

s = input("Enter string: ")
count, palindromes = count_palindromes(s)

print("Total palindromic substrings:", count)
print("All palindromic substrings:")
for palindrome in palindromes:
    print(palindrome)
