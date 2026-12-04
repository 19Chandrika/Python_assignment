# 62. Rat in a Maze Using Backtracking
def solve_maze(maze, n):
    solution = [[0] * n for _ in range(n)]

    def is_safe(x, y):
        return (0 <= x < n and
                0 <= y < n and
                maze[x][y] == 1 and
                solution[x][y] == 0)

    def solve(x, y):
        # Check destination
        if x == n - 1 and y == n - 1:
            solution[x][y] = 1
            return True

        if is_safe(x, y):

            # Mark current cell
            solution[x][y] = 1

            # Move Down
            if solve(x + 1, y):
                return True

            # Move Right
            if solve(x, y + 1):
                return True

            # Move Up
            if solve(x - 1, y):
                return True

            # Move Left
            if solve(x, y - 1):
                return True

            # Backtrack
            solution[x][y] = 0

        return False

    if maze[0][0] == 0 or maze[n-1][n-1] == 0:
        print("No valid path exists")
        return

    if solve(0, 0):
        print("Solution Path:")

        for row in solution:
            print(*row)
    else:
        print("No valid path exists")

maze = [
    [1, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 1, 0, 0],
    [1, 1, 1, 1]
]
n = len(maze)
solve_maze(maze, n)