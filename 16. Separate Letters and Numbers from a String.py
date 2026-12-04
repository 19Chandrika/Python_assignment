# 16. Separate Letters and Numbers from a String 
def separate_letters_numbers(s):
    letters = ""
    numbers = ""
    for char in s:
        if char.isalpha():
            letters += char
        elif char.isdigit():
            numbers += char

    return letters, numbers
s = input("Enter a string: ")
letters, numbers = separate_letters_numbers(s)
print("Letters:", letters)
print("Numbers:", numbers)