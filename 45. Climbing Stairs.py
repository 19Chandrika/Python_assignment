# 45. Climbing Stairs – Count Ways and Print All Patterns
def climbStairs(n):
    result = []

    def backtrack(remaining, path):
        if remaining == 0:
            result.append(path.copy())
            return

        # Take 1 step
        if remaining >= 1:
            path.append(1)
            backtrack(remaining - 1, path)
            path.pop()

        # Take 2 steps
        if remaining >= 2:
            path.append(2)
            backtrack(remaining - 2, path)
            path.pop()

    backtrack(n, [])
    print("Total number of ways:", len(result))
    print("All possible patterns:")
    for pattern in result:
        print(" + ".join(map(str, pattern)), "=", n)

n = int(input("Enter number of stairs: "))
climbStairs(n)