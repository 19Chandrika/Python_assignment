# 54. Generator Function to Extract Vowels from a Given Name 
def getvowels(name):
    vowels = "aeiouAEIOU"

    for ch in name:
        if ch in vowels:
            yield ch

name = input("Enter your name: ")
for vowel in getvowels(name):
    print(vowel)