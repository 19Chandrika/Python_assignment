# 26. Sum of unique elements Given an array of integers, find the sum of unique elements in the array.
#  An element is considered unique if it appears only once in the array. 
# In addition to the sum, also print the elements that contributed to the sum. 
def sum_of_unique_elements(arr):
    from collections import Counter
    count = Counter(arr)
    unique_elements = [num for num, freq in count.items() if freq == 1]
    total_sum = sum(unique_elements)
    return total_sum, unique_elements
arr = list(map(int, input().split()))
total_sum, unique_elements = sum_of_unique_elements(arr)
print(total_sum)
print(*unique_elements)