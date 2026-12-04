# 4. Decode Ways with Pattern Generation You have intercepted a secret message encoded as a string s containing only digits. 
# The message is decoded using the mapping: • "1" → 'A', "2" → 'B', …, "26" → 'Z'  A message can be decoded in multiple ways because: 
# • A single digit can map to a letter  • Two digits together can also form a valid letter (if between 10 and 26)  Your Task: 1. 
# Compute the total number of ways to decode the string  2. Also print all possible decoded strings (patterns)  A decoding is valid only if: 
# • No segment starts with '0' 
# • Valid numbers are from 1 to 26 only
def decode_ways(s):
    result = []

    def backtrack(index, current):
        # If all digits are processed
        if index == len(s):
            result.append(current)
            return

        # Single digit decoding
        if s[index] != '0':
            num = int(s[index])
            char = chr(64 + num)

            backtrack(index + 1, current + char)

        # Two digit decoding
        if index + 1 < len(s):
            num = int(s[index:index + 2])

            if 10 <= num <= 26:
                char = chr(64 + num)

                backtrack(index + 2, current + char)

    backtrack(0, "")
    return result

s = input("Enter the encoded string: ")
patterns = decode_ways(s)
print("Total number of ways:", len(patterns))
print("All possible decoded strings:")
for pattern in patterns:
    print(pattern)