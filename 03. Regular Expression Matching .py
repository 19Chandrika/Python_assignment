# 3. Regular Expression Matching 
# Given an input string s and a pattern p, 
# implement regular expression matching with support for '.' and '*' where: • '.' Matches any single character. 
# • '*' Matches zero or more of the preceding elements.
# Return a boolean indicating whether the matching covers the entire input string (not partial).
def isMatch(s, p):
    m = len(s)
    n = len(p)

    dp = [[False] * (n + 1) for _ in range(m + 1)]

    dp[0][0] = True

    # Handle patterns like a*, a*b*, etc.
    for j in range(2, n + 1):
        if p[j - 1] == '*':
            dp[0][j] = dp[0][j - 2]

    # Fill the DP table
    for i in range(1, m + 1):
        for j in range(1, n + 1):

            if p[j - 1] == '.' or p[j - 1] == s[i - 1]:
                dp[i][j] = dp[i - 1][j - 1]

            elif p[j - 1] == '*':
                dp[i][j] = dp[i][j - 2]

                if p[j - 2] == '.' or p[j - 2] == s[i - 1]:
                    dp[i][j] = dp[i][j] or dp[i - 1][j]

    return dp[m][n]

s = input("Enter string: ")
p = input("Enter pattern: ")

if isMatch(s, p):
    print("True")
else:
    print("False")