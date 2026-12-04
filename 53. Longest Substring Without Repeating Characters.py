# 53. Longest Substring Without Repeating Characters Using Sliding Window Technique
def lengthOfLongestSubstring(s):
    seen = {}
    left = 0
    max_length = 0

    for right in range(len(s)):
        if s[right] in seen and seen[s[right]] >= left:
            left = seen[s[right]] + 1

        seen[s[right]] = right

        max_length = max(max_length, right - left + 1)

    return max_length

s = input()
print(lengthOfLongestSubstring(s))