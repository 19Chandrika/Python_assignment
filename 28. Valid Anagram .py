
# 28. Valid Anagram 
# You are given two strings: s and t  Your task is to determine whether t is an anagram of s. 
def isAnagram(s, t):
    if len(s) != len(t):
        return False

    return sorted(s) == sorted(t)

s = input()
t = input()
print(isAnagram(s, t))