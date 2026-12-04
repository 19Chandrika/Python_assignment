# 60. A smart industrial monitoring system stores numerical sensor readings, such as temperature values, in a NumPy array: [10, 20, 30, 40, 50]
#Develop a Python program that:
# 1. Creates a NumPy array containing numerical sensor readings. 
# 2. Displays the original array. 
# 3. Accepts the insertion position from the user. 
# 4. Accepts a new element as input. 
# 5. Uses isdigit() to check whether the entered element contains only digits. 
# 6. Raises a ValueError if the user enters a character, string, decimal value, or any non-digit input. 
# 7. Checks whether the insertion position is valid. 
# 8. Raises an IndexError for an invalid position. 
# 9. Inserts the valid numerical element into the NumPy array. 
# 10.Uses try, except, and finally blocks for exception handling. 

import numpy as np

arr = np.array([10, 20, 30, 40, 50])

print("Original Array:", arr)

try:
    pos = int(input("Enter insertion position: "))
    element = input("Enter new sensor reading: ")

    # Validate the element
    if not element.isdigit():
        raise ValueError("Only integer digits are allowed.")

    # Validate the position
    if pos < 0 or pos > len(arr):
        raise IndexError("Invalid insertion position.")

    # Insert the element
    arr = np.insert(arr, pos, int(element))

    print("Updated Array:", arr)

except ValueError as e:
    print("ValueError:", e)

except IndexError as e:
    print("IndexError:", e)

finally:
    print("Insertion operation completed.")