# 41. Find All Words in Grid 
def findWords(board, words):
    # Build Trie
    trie = {}

    for word in words:
        node = trie

        for char in word:
            node = node.setdefault(char, {})

        node["$"] = word

    rows = len(board)
    cols = len(board[0])
    result = []

    def dfs(r, c, node):
        char = board[r][c]

        if char not in node:
            return

        node = node[char]

        # Complete word found
        if "$" in node:
            result.append(node["$"])
            del node["$"]

        # Mark cell as visited
        board[r][c] = "#"

        # Explore four directions
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nr = r + dr
            nc = c + dc

            if (0 <= nr < rows and
                0 <= nc < cols and
                board[nr][nc] != "#"):

                dfs(nr, nc, node)

        # Restore cell
        board[r][c] = char

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, trie)

    return result

m, n = map(int, input().split())
board = [list(input().strip()) for _ in range(m)]
k = int(input())
words = [input().strip() for _ in range(k)]
print(findWords(board, words))