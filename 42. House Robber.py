# 42. House Robber
# Problem: You are given an array where each element represents the money in a house. 
# You cannot rob two adjacent houses.Find the maximum amount of money you can rob.
def rob(nums):
    prev1 = 0
    prev2 = 0

    for money in nums:
        current = max(prev1, prev2 + money)
        prev2 = prev1
        prev1 = current
    return prev1
nums = list(map(int, input("Enter house money: ").split()))
print("Maximum money:", rob(nums))