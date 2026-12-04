# 36. Generate Parentheses Given n pairs of parentheses, 
# write a function to generate all combinations of well-formed parentheses. 
def generateParenthesis(n):
    result = []

    def backtrack(current, open_count, close_count):
        # If all parentheses are used
        if len(current) == 2 * n:
            result.append(current)
            return

        # Add opening parenthesis
        if open_count < n:
            backtrack(current + "(", open_count + 1, close_count)

        # Add closing parenthesis
        if close_count < open_count:
            backtrack(current + ")", open_count, close_count + 1)

    backtrack("", 0, 0)
    return result
n = int(input("Enter n: "))
print(generateParenthesis(n))