# 22. Midpoint of Line Segment
# You are given the coordinates of two endpoints of a line segment: (x₁, y₁) and (x₂, y₂).
# Your task is to compute the midpoint of the line segment.
# Return the midpoint as a pair of coordinates (mx, my).
def midpoint(x1, y1, x2, y2):
    mx = (x1 + x2) / 2
    my = (y1 + y2) / 2
    return (mx, my)
x1, y1 = map(float, input().split())
x2, y2 = map(float, input().split())
mx, my = midpoint(x1, y1, x2, y2)
print(mx, my)