#  47. Sum of Odd Numbers in a List 
def sum_odd_numbers(arr):
    total = 0

    for num in arr:
        if num % 2 != 0:
            total += num

    return total

arr = list(map(int, input("Enter list elements: ").split()))
result = sum_odd_numbers(arr)
print("Sum of odd numbers:", result)