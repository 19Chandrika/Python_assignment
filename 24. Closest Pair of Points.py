# 24. Closest Pair of Points You are given a list of n points in a 2D plane, where each point is represented as (x, y). 
# Your task is to determine the minimum Euclidean distance between any two distinct points. 
# Return the minimum distance between any pair of points. 
def closest_pair(points):
    import math
    min_distance = float('inf')
    n = len(points)
    for i in range(n):
        for j in range(i + 1, n):
            p1 = points[i]
            p2 = points[j]
            distance = math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)
            min_distance = min(min_distance, distance)
    return min_distance
n = int(input())
points = []
for i in range(n):
    x, y = map(int, input().split())
    points.append((x, y))
print(closest_pair(points))