# 38. Container With Most Water
def maxArea(height):
    left = 0
    right = len(height) - 1
    max_water = 0

    while left < right:
        width = right - left
        water_height = min(height[left], height[right])

        area = width * water_height
        max_water = max(max_water, area)

        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return max_water

height = list(map(int, input().split()))
print(maxArea(height))