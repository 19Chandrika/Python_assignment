# 50. Remove Elements Greater Than 20 Using Decorator and Filter
def my_decorator(func):
    def wrapper(nums):
        result = func(nums)
        return list(result)
    return wrapper

@my_decorator
def filter_numbers(nums):
    return filter(lambda x: x <= 20, nums)

nums = [5, 10, 23, 40, 8]
print(filter_numbers(nums))