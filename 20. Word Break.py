# 20. Word Break – Print All Valid Segmentations
def wordBreak(s, wordDict):

    word_set = set(wordDict)

    def solve(index):

        if index == len(s):
            return [""]

        result = []

        for end in range(index + 1, len(s) + 1):

            word = s[index:end]

            if word in word_set:

                remaining = solve(end)

                for pattern in remaining:
                    if pattern:
                        result.append(word + " " + pattern)
                    else:
                        result.append(word)

        return result

    return solve(0)
s = input().strip()
wordDict = input().split()
result = wordBreak(s, wordDict)
if result:
    print("Can Segment: true")
    print("Segmentations:")

    for pattern in result:
        print(pattern)
else:
    print("Can Segment: false")
    print("Segmentations: None")