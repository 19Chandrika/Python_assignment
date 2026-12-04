# 11. Missing Number
def missingNumber(nums):
    n = len(nums)
    total = n * (n + 1) // 2
    return total - sum(nums)

nums = list(map(int, input("Enter array of numbers: ").split()))
print("Missing number:", missingNumber(nums))