# 56. Move All Zeros to the End of a List While Maintaining the Order of Non-Zero Elements 
def move_zeros(arr):
    non_zero_index = 0

    for i in range(len(arr)):
        if arr[i] != 0:
            arr[non_zero_index] = arr[i]
            non_zero_index += 1

    for i in range(non_zero_index, len(arr)):
        arr[i] = 0

    return arr
arr = list(map(int, input("Enter list elements: ").split()))
result = move_zeros(arr)
print("Result:", result)