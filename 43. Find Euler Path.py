# 43. Find Euler Path 
def findEulerPath(n, edges):
    graph = [[] for _ in range(n)]
    degree = [0] * n

    # Build graph
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

        degree[u] += 1
        degree[v] += 1

    print("Degrees of nodes:")
    for i in range(n):
        print(f"Node {i}: {degree[i]}")

    # Find odd degree nodes
    odd = [i for i in range(n) if degree[i] % 2 != 0]

    print("Odd degree nodes:", odd)

    # Find starting node
    start = next((i for i in range(n) if degree[i] > 0), 0)

    if len(odd) not in (0, 2):
        print("Euler Path does not exist")
        return

    if len(odd) == 2:
        start = odd[0]

    # Check connectivity
    visited = set()

    def dfs(node):
        visited.add(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)

    dfs(start)

    for i in range(n):
        if degree[i] > 0 and i not in visited:
            print("Graph is disconnected")
            print("Euler Path does not exist")
            return

    # Hierholzer's Algorithm
    path = []
    used = set()
    def find_path(node):
        while graph[node]:
            neighbor = graph[node].pop()

            edge = tuple(sorted((node, neighbor)))

            if edge not in used:
                used.add(edge)
                find_path(neighbor)

        path.append(node)

    find_path(start)
    path.reverse()

    print("Starting node:", start)
    print("Euler Path:", path)

n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

edges = []

for _ in range(e):
    u, v = map(int, input().split())
    edges.append((u, v))
findEulerPath(n, edges)