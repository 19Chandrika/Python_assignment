# 1. Single Number: Given a non-empty array of integers nums, every element appears twice except for one. 
# Find that single one. You must implement a solution with a linear runtime complexity and use only constant extra space.
class Solution:
    def singleNumber(self, nums):
        result = 0

        for num in nums:
            result ^= num

        return result

nums = list(map(int, input("Enter numbers: ").split()))
solution = Solution()
print("Single number:", solution.singleNumber(nums))
'-----------------------------------------------------------------------'

# 2. Find Palindromes in a Given Range 
# • You are given two integers m and n representing a range. 
# • Your task is to find and return all numbers within the range [m, n] that are palindromes. 
# • A number is a palindrome if it reads the same forward and backward. 
def find_palindromes(m, n):
    result = []

    for num in range(m, n + 1):
        if str(num) == str(num)[::-1]:
            result.append(num)

    return result

m = int(input("Enter m: "))
n = int(input("Enter n: "))

print(find_palindromes(m, n))
'-----------------------------------------------------------------------'

# 3. Regular Expression Matching 
# Given an input string s and a pattern p, 
# implement regular expression matching with support for '.' and '*' where: • '.' Matches any single character. 
# • '*' Matches zero or more of the preceding elements.
# Return a boolean indicating whether the matching covers the entire input string (not partial).
def isMatch(s, p):
    m = len(s)
    n = len(p)

    dp = [[False] * (n + 1) for _ in range(m + 1)]

    dp[0][0] = True

    # Handle patterns like a*, a*b*, etc.
    for j in range(2, n + 1):
        if p[j - 1] == '*':
            dp[0][j] = dp[0][j - 2]

    # Fill the DP table
    for i in range(1, m + 1):
        for j in range(1, n + 1):

            if p[j - 1] == '.' or p[j - 1] == s[i - 1]:
                dp[i][j] = dp[i - 1][j - 1]

            elif p[j - 1] == '*':
                dp[i][j] = dp[i][j - 2]

                if p[j - 2] == '.' or p[j - 2] == s[i - 1]:
                    dp[i][j] = dp[i][j] or dp[i - 1][j]

    return dp[m][n]

s = input("Enter string: ")
p = input("Enter pattern: ")

if isMatch(s, p):
    print("True")
else:
    print("False")
'-----------------------------------------------------------------------'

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
'------------------------------------------------------------------------'

# 5. Balanced Binary Tree Given a binary tree, determine if it is height-balanced. 
# Constraints: • The number of nodes in the tree is in the range [0, 5000]. 
# • -104 <= Node.val <= 104 
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isBalanced(self, root):

        def height(node):
            if node is None:
                return 0

            left_height = height(node.left)

            if left_height == -1:
                return -1

            right_height = height(node.right)

            if right_height == -1:
                return -1

            if abs(left_height - right_height) > 1:
                return -1

            return max(left_height, right_height) + 1

        return height(root) != -1

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

solution = Solution()

if solution.isBalanced(root):
    print("True")
else:
    print("False")
'-----------------------------------------------------------------------'

# 6. Reverse Integer: Given a signed 32-bit integer x, return x with its digits reversed. 
# If reversing x causes the value to go outside the signed 32-bit integer range [-231, 231 - 1], then return 0. 
# Assume the environment does not allow you to store 64-bit integers (signed or unsigned). 
# Constraints: 
# • -231 <= x <= 231 - 1 
def reverse_integer(x):
    INT_MIN = -2**31
    INT_MAX = 2**31 - 1

    sign = -1 if x < 0 else 1
    x = abs(x)
    reversed_num = int(str(x)[::-1])
    reversed_num = reversed_num * sign

    if reversed_num < INT_MIN or reversed_num > INT_MAX:
        return 0

    return reversed_num

x = int(input("Enter an integer: "))
print("Reversed integer:", reverse_integer(x))
'-----------------------------------------------------------------------'

# 7. Minimize Maximum Consecutive Zeros with Construction 
from itertools import combinations

def max_consecutive_zeros(s):
    count = 0
    max_count = 0

    for ch in s:
        if ch == '0':
            count += 1
            max_count = max(max_count, count)
        else:
            count = 0

    return max_count

def minimize_zeros(L, K):

    all_strings = []

    # Generate all possible positions for K ones
    for positions in combinations(range(L), K):

        s = ['0'] * L

        for pos in positions:
            s[pos] = '1'

        binary_string = ''.join(s)

        zero_count = max_consecutive_zeros(binary_string)

        all_strings.append((binary_string, zero_count))

    # Print all valid binary strings
    print("All possible binary strings:")

    for s, count in all_strings:
        print(s, "->", count)

    # Find minimum longest zero block
    minimum = min(count for s, count in all_strings)

    # Find optimal strings
    print("\nOptimal strings:")

    for s, count in all_strings:
        if count == minimum:
            print(s)

    print("\nMinimum longest zero block:", minimum)

L, K = map(int, input("Enter L and K: ").split())

minimize_zeros(L, K)
'-----------------------------------------------------------------------'

# 8. Merge Triplets to Form Target Triplet 
def mergeTriplets(triplets, target):
    x, y, z = target

    found = [False, False, False]

    for a, b, c in triplets:

        # Ignore triplets that exceed target
        if a > x or b > y or c > z:
            continue

        if a == x:
            found[0] = True

        if b == y:
            found[1] = True

        if c == z:
            found[2] = True

    return all(found)

n = int(input("Enter number of triplets: "))

triplets = []

for i in range(n):
    triplet = list(map(int, input().split()))
    triplets.append(triplet)

target = list(map(int, input("Enter target triplet: ").split()))

print(mergeTriplets(triplets, target))
'-----------------------------------------------------------------------'

# 9. Palindromic Substrings with Pattern Listing 
def count_palindromes(s):
    n = len(s)
    count = 0
    result = []

    def expand(left, right):
        nonlocal count

        while left >= 0 and right < n and s[left] == s[right]:
            palindrome = s[left:right + 1]

            result.append(palindrome)
            count += 1

            left -= 1
            right += 1

    for i in range(n):
        # Odd-length palindromes
        expand(i, i)

        # Even-length palindromes
        expand(i, i + 1)

    return count, result

s = input("Enter string: ")
count, palindromes = count_palindromes(s)

print("Total palindromic substrings:", count)
print("All palindromic substrings:")
for palindrome in palindromes:
    print(palindrome)
'------------------------------------------------------------------------'

# 10. Kth Smallest Element in a BST
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def kthSmallest(self, root, k):
        result = []

        def inorder(node):
            if node is None:
                return

            inorder(node.left)
            result.append(node.val)
            inorder(node.right)

        inorder(root)
        return result[k - 1]

root = TreeNode(3)
root.left = TreeNode(1)
root.right = TreeNode(4)
root.left.right = TreeNode(2)
k = int(input("Enter k: "))
solution = Solution()
print("Kth smallest element:", solution.kthSmallest(root, k))
'-----------------------------------------------------------------------'

# 11. Missing Number
def missingNumber(nums):
    n = len(nums)
    total = n * (n + 1) // 2
    return total - sum(nums)

nums = list(map(int, input("Enter array of numbers: ").split()))
print("Missing number:", missingNumber(nums))
'-----------------------------------------------------------------------'

# 12. Coin Change:  
# You are given an integer array coin representing coins of different denominations and an integer amount representing a total amount of money.
def coinChange(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = min(dp[i], dp[i - coin] + 1)

    return dp[amount] if dp[amount] != float('inf') else -1

coins = list(map(int, input("Enter coin denominations: ").split()))
amount = int(input("Enter target amount: "))
print("Minimum coins needed:", coinChange(coins, amount))
'-----------------------------------------------------------------------'

# 13. Cheapest Flights Within K Stops
def findCheapestPrice(n, flights, src, dst, k):
    INF = float('inf')
    dist = [INF] * n
    dist[src] = 0

    # At most k stops means k + 1 flights
    for i in range(k + 1):
        temp = dist.copy()
        for u, v, price in flights:
            if dist[u] != INF:
                temp[v] = min(temp[v], dist[u] + price)
        dist = temp
    if dist[dst] == INF:
        return -1
    return dist[dst]

n = int(input("Enter number of cities: "))
m = int(input("Enter number of flights: "))
flights = []
print("Enter flights (from, to, price):")

for i in range(m):
    flight = list(map(int, input().split()))
    flights.append(flight)
src = int(input("Enter source city: "))
dst = int(input("Enter destination city: "))
k = int(input("Enter maximum stops: "))
result = findCheapestPrice(n, flights, src, dst, k)
print("Cheapest price:", result)
'-----------------------------------------------------------------------'

# 14. Merge K Sorted Lists
import heapq
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def mergeKLists(lists):
    heap = []
    for i, l in enumerate(lists):
        if l:
            heapq.heappush(heap, (l.val, i, l))
    dummy = ListNode(0)
    current = dummy
    while heap:
        val, i, node = heapq.heappop(heap)
        current.next = ListNode(val)
        current = current.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next
# Create linked list
def createList(arr):
    dummy = ListNode(0)
    current = dummy

    for num in arr:
        current.next = ListNode(num)
        current = current.next

    return dummy.next
# Print linked list
def printList(head):
    while head:
        print(head.val, end=" ")
        head = head.next

k = int(input("Enter number of lists: "))
lists = []
for i in range(k):
    arr = list(map(int, input().split()))
    lists.append(createList(arr))
result = mergeKLists(lists)
print("Merged list:")
printList(result)
'-----------------------------------------------------------------------'

# 15. Reverse Bits: Reverse bits of a given 32 bits signed integer.
def reverseBits(n):
    result = 0
    for i in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result
'-----------------------------------------------------------------------'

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
'-----------------------------------------------------------------------'

# 17. Merge Intervals
def merge(intervals):
    # Step 1: Sort intervals based on starting time
    intervals.sort()
    result = []
    # Step 2: Traverse each interval
    for interval in intervals:

        # Step 3: If result is empty or no overlap
        if not result or result[-1][1] < interval[0]:
            result.append(interval)
        else:
            # Step 4: Merge overlapping intervals
            result[-1][1] = max(result[-1][1], interval[1])
    return result
n = int(input("Enter number of intervals: "))
intervals = []
for i in range(n):
    start, end = map(int, input().split())
    intervals.append([start, end])
print(merge(intervals))
'-----------------------------------------------------------------------'

# 18. Maximum Product Subarray
def maxProduct(nums):
    max_product = nums[0]
    min_product = nums[0]
    result = nums[0]
    for i in range(1, len(nums)):
        num = nums[i]
        if num < 0:
            max_product, min_product = min_product, max_product
        max_product = max(num, max_product * num)
        min_product = min(num, min_product * num)

        result = max(result, max_product)
    return result
nums = list(map(int, input().split()))
print(maxProduct(nums))
'-----------------------------------------------------------------------'

# 19. Minimum Team Selection to Cover Required Skills You are given: 
# 1. A list of required technical skills for a project  
# 2. A list of N candidates, where each candidate possesses a subset of these skills  
# Your task is to select the smallest possible team (minimum number of candidates) such that all required skills are covered. 
# Return the indices of selected candidates (0-based indexing) forming the smallest team. 
def smallest_team(required_skills, candidates):

    n = len(required_skills)

    # Map each skill to a bit position
    skill_map = {
        skill: i for i, skill in enumerate(required_skills)
    }

    # Convert each candidate's skills into a bitmask
    masks = []

    for candidate in candidates:
        mask = 0

        for skill in candidate:
            if skill in skill_map:
                mask |= (1 << skill_map[skill])

        masks.append(mask)

    # All skills covered
    target = (1 << n) - 1

    # DP: mask -> selected candidate indices
    dp = {0: []}

    for i, mask in enumerate(masks):

        for state, team in list(dp.items()):

            new_state = state | mask

            if new_state not in dp or len(dp[new_state]) > len(team) + 1:
                dp[new_state] = team + [i]

    return dp[target]

required_skills = input().split()
N = int(input())
candidates = []
for i in range(N):
    candidates.append(input().split())

result = smallest_team(required_skills, candidates)
print(*result)
'-----------------------------------------------------------------------'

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
'-----------------------------------------------------------------------'

# 21. Number of 1 Bits:
# Given a positive integer n, 
# write a function that returns the number of set bits in its binary representation (also known as the Hamming weight). 
def hammingWeight(n):
    count = 0
    while n:
        count += 1
        n = n & (n - 1)

    return count
n = int(input())
print(hammingWeight(n))
'-----------------------------------------------------------------------'

# 22. Midpoint of Line Segment
# You are given the coordinates of two endpoints of a line segment: (x₁, y₁) and (x₂, y₂).
# Your task is to compute the midpoint of the line segment.
# Return the midpoint as a pair of coordinates (mx, my).
def midpoint(x1, y1, x2, y2):
    mx = (x1 + x2) / 2
    my = (y1 + y2) / 2
    return (mx, my)
x1, y1 = map(float, input().split())
x2, y2 = map(float, input().split())
mx, my = midpoint(x1, y1, x2, y2)
print(mx, my)
'-----------------------------------------------------------------------'

# 23. Sum of Cubes in a Given Range You are given two integers a and b representing a range. 
# Your task is to compute the sum of cubes of all integers from a to b (inclusive). 
# Mathematically, you need to calculate: Constraints: 𝒂𝟑 +(𝒂+𝟏)𝟑+(𝒂+𝟐)𝟑+⋯+𝒃𝟑 
def sum_of_cubes(a, b):
    total = 0
    for num in range(a, b + 1):
        total += num ** 3
    return total
a, b = map(int, input().split())
print(sum_of_cubes(a, b))
'-----------------------------------------------------------------------'

# 24. Closest Pair of Points You are given a list of n points in a 2D plane, where each point is represented as (x, y). 
# Your task is to determine the minimum Euclidean distance between any two distinct points. 
# Return the minimum distance between any pair of points. 
def closest_pair(points):
    import math
    min_distance = float('inf')
    n = len(points)
    for i in range(n):
        for j in range(i + 1, n):
            p1 = points[i]
            p2 = points[j]
            distance = math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)
            min_distance = min(min_distance, distance)
    return min_distance
n = int(input())
points = []
for i in range(n):
    x, y = map(int, input().split())
    points.append((x, y))
print(closest_pair(points))
'-----------------------------------------------------------------------'

# 25. Count Trailing Zeros in Binary: 
#  Trailing zeros are counted from the rightmost side until the first ‘1’ appears. 
def trailingZeros(n):
    if n == 0:
        return 0
    count = 0
    while (n & 1) == 0:
        count += 1
        n >>= 1
    return count
n = int(input())
print(trailingZeros(n))
'-----------------------------------------------------------------------'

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
'-----------------------------------------------------------------------'

# 27. Invert Binary Tree: Given the root of a binary tree, invert the tree, and return its root. 
# Constraints: • The number of nodes in the tree is in the range [0, 100].
#  • -100 <= Node.val <= 100 
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def invertTree(root):
    if root is None:
        return None
    # Swap left and right children
    root.left, root.right = root.right, root.left
    # Invert left subtree
    invertTree(root.left)
    # Invert right subtree
    invertTree(root.right)
    return root
'------------------------------------------------------------------------'

# 28. Valid Anagram 
# You are given two strings: s and t  Your task is to determine whether t is an anagram of s. 
def isAnagram(s, t):
    if len(s) != len(t):
        return False

    return sorted(s) == sorted(t)

s = input()
t = input()
print(isAnagram(s, t))
'-----------------------------------------------------------------------'

# 29. Happy Number:  
def isHappy(n):
    seen = set()
    while n != 1:
        if n in seen:
            return False
        seen.add(n)
        total = 0
        while n > 0:
            digit = n % 10
            total += digit ** 2
            n //= 10
        n = total
    return True
n = int(input())
print(isHappy(n))
'-----------------------------------------------------------------------'

# 30. Set Matrix Zeroes
def setZeroes(matrix):
    rows = set()
    cols = set()
    m = len(matrix)
    n = len(matrix[0])

    # Find all zero positions
    for i in range(m):
        for j in range(n):
            if matrix[i][j] == 0:
                rows.add(i)
                cols.add(j)
    # Set entire rows and columns to zero
    for i in range(m):
        for j in range(n):
            if i in rows or j in cols:
                matrix[i][j] = 0
    return matrix
m, n = map(int, input().split())
matrix = []
for i in range(m):
    matrix.append(list(map(int, input().split())))
setZeroes(matrix)
for row in matrix:
    print(*row)
'-----------------------------------------------------------------------'

# 31. Card Probability and Category Frequency
def cardProbability(cards):

    total = len(cards)

    ace = 0
    face = 0
    red = 0
    black = 0

    for card in cards:

        # Extract rank and suit
        if card.startswith("10"):
            rank = "10"
            suit = card[2]
        else:
            rank = card[0]
            suit = card[1]

        # Count Aces
        if rank == "A":
            ace += 1

        # Count Face cards
        if rank in ["J", "Q", "K"]:
            face += 1

        # Count Red cards
        if suit in ["H", "D"]:
            red += 1

        # Count Black cards
        if suit in ["S", "C"]:
            black += 1

    # Calculate probabilities
    probabilities = {
        "Ace": ace / total,
        "Face Card": face / total,
        "Red Card": red / total
    }

    black_probability = black / total

    # Find most frequent category
    most_frequent = max(probabilities, key=probabilities.get)

    print("Ace Probability:", probabilities["Ace"])
    print("Face Card Probability:", probabilities["Face Card"])
    print("Red Card Probability:", probabilities["Red Card"])
    print("Most Frequent Category:", most_frequent)
    print("Black Card Probability:", black_probability)

n = int(input("Enter number of cards: "))
cards = input("Enter cards: ").split()
cardProbability(cards)
'-----------------------------------------------------------------------'

# 32. Toggle K-th Bit:  XOR flips the selected bit.
def toggleKthBit(n, k):
    return n ^ (1 << k)
n=input("Enter number: ")
k=int(input("Enter k: "))
result = toggleKthBit(int(n), k)
print("Result after toggling k-th bit:", result)
'-----------------------------------------------------------------------'

# 33. Plus One:  
def plusOne(digits):
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0
    return [1] + digits

digits = list(map(int, input().split()))
print(plusOne(digits))
'-----------------------------------------------------------------------'

# 34. String Transformation with Given Substring
def transform(s, sub):
    start = s.find(sub)
    result = ""
    for ch in sub:
        if ch == 'a':
            result += 'z'
        else:
            result += chr(ord(ch) - 1)
    return s[:start] + result + s[start + len(sub):]
s = input()
sub = input()
print(transform(s, sub))
'-----------------------------------------------------------------------'

# 35. Trapping Rain Water  
def trap(height):
    left = 0
    right = len(height) - 1

    left_max = 0
    right_max = 0
    water = 0

    while left < right:

        if height[left] < height[right]:

            if height[left] >= left_max:
                left_max = height[left]
            else:
                water += left_max - height[left]

            left += 1

        else:

            if height[right] >= right_max:
                right_max = height[right]
            else:
                water += right_max - height[right]

            right -= 1

    return water
height = list(map(int, input("Enter heights: ").split()))
print("Trapped water:", trap(height))
'-----------------------------------------------------------------------'

# 36. Generate Parentheses Given n pairs of parentheses, 
# write a function to generate all combinations of well-formed parentheses. 
def generateParenthesis(n):
    result = []

    def backtrack(current, open_count, close_count):
        # If all parentheses are used
        if len(current) == 2 * n:
            result.append(current)
            return

        # Add opening parenthesis
        if open_count < n:
            backtrack(current + "(", open_count + 1, close_count)

        # Add closing parenthesis
        if close_count < open_count:
            backtrack(current + ")", open_count, close_count + 1)

    backtrack("", 0, 0)
    return result
n = int(input("Enter n: "))
print(generateParenthesis(n))
'-----------------------------------------------------------------------'

# 37. Spiral Matrix:  
# Given an m x n matrix, return all elements of the matrix in spiral order. 
def spiralOrder(matrix):
    result = []
    top = 0
    bottom = len(matrix) - 1
    left = 0
    right = len(matrix[0]) - 1

    while top <= bottom and left <= right:

        # 1. Traverse left to right
        for i in range(left, right + 1):
            result.append(matrix[top][i])
        top += 1

        # 2. Traverse top to bottom
        for i in range(top, bottom + 1):
            result.append(matrix[i][right])
        right -= 1

        # 3. Traverse right to left
        if top <= bottom:
            for i in range(right, left - 1, -1):
                result.append(matrix[bottom][i])
            bottom -= 1

        # 4. Traverse bottom to top
        if left <= right:
            for i in range(bottom, top - 1, -1):
                result.append(matrix[i][left])
            left += 1

    return result

m = int(input("Enter rows: "))
n = int(input("Enter columns: "))
matrix = []
for i in range(m):
    row = list(map(int, input().split()))
    matrix.append(row)

print(spiralOrder(matrix))
'-----------------------------------------------------------------------'

# 38. Container With Most Water
def maxArea(height):
    left = 0
    right = len(height) - 1
    max_water = 0

    while left < right:
        width = right - left
        water_height = min(height[left], height[right])

        area = width * water_height
        max_water = max(max_water, area)

        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return max_water

height = list(map(int, input().split()))
print(maxArea(height))
'-----------------------------------------------------------------------'

# 39. Matrix Chain Multiplication  
def matrixChainOrder(p):
    n = len(p) - 1

    dp = [[0] * n for _ in range(n)]

    # Length of chain
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            dp[i][j] = float('inf')

            for k in range(i, j):
                cost = (
                    dp[i][k]
                    + dp[k + 1][j]
                    + p[i] * p[k + 1] * p[j + 1]
                )

                dp[i][j] = min(dp[i][j], cost)

    return dp[0][n - 1]

p = list(map(int, input("Enter dimensions: ").split()))
print("Minimum multiplications:", matrixChainOrder(p))
'-----------------------------------------------------------------------'

# 40. Validate and complete a 9×9 Sudoku Board 
def validate_board(board):
    # Check rows
    for i in range(9):
        seen = set()

        for j in range(9):
            num = board[i][j]

            if num != '.':
                if num in seen:
                    return False, f"Duplicate {num} in row {i + 1}"
                seen.add(num)

    # Check columns
    for j in range(9):
        seen = set()

        for i in range(9):
            num = board[i][j]

            if num != '.':
                if num in seen:
                    return False, f"Duplicate {num} in column {j + 1}"
                seen.add(num)

    # Check 3x3 boxes
    for box_row in range(0, 9, 3):
        for box_col in range(0, 9, 3):
            seen = set()

            for i in range(box_row, box_row + 3):
                for j in range(box_col, box_col + 3):
                    num = board[i][j]

                    if num != '.':
                        if num in seen:
                            return False, "Duplicate in 3x3 box"
                        seen.add(num)

    return True, "Valid Sudoku"

def solve_sudoku(board):
    for i in range(9):
        for j in range(9):

            if board[i][j] == '.':
                for num in '123456789':

                    board[i][j] = num

                    valid, _ = validate_board(board)

                    if valid and solve_sudoku(board):
                        return True

                    board[i][j] = '.'

                return False

    return True


def print_board(board):
    for row in board:
        print(" ".join(row))

board = []

for _ in range(9):
    row = input().split()
    board.append(row)

valid, reason = validate_board(board)

if not valid:
    print("False:", reason)

elif solve_sudoku(board):
    print("Completed Sudoku:")
    print_board(board)

else:
    print("No solution exists")
'-----------------------------------------------------------------------'

# 41. Find All Words in Grid 
def findWords(board, words):
    # Build Trie
    trie = {}

    for word in words:
        node = trie

        for char in word:
            node = node.setdefault(char, {})

        node["$"] = word

    rows = len(board)
    cols = len(board[0])
    result = []

    def dfs(r, c, node):
        char = board[r][c]

        if char not in node:
            return

        node = node[char]

        # Complete word found
        if "$" in node:
            result.append(node["$"])
            del node["$"]

        # Mark cell as visited
        board[r][c] = "#"

        # Explore four directions
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nr = r + dr
            nc = c + dc

            if (0 <= nr < rows and
                0 <= nc < cols and
                board[nr][nc] != "#"):

                dfs(nr, nc, node)

        # Restore cell
        board[r][c] = char

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, trie)

    return result

m, n = map(int, input().split())
board = [list(input().strip()) for _ in range(m)]
k = int(input())
words = [input().strip() for _ in range(k)]
print(findWords(board, words))
'-----------------------------------------------------------------------'

# 42. House Robber
# Problem: You are given an array where each element represents the money in a house. 
# You cannot rob two adjacent houses.Find the maximum amount of money you can rob.
def rob(nums):
    prev1 = 0
    prev2 = 0

    for money in nums:
        current = max(prev1, prev2 + money)
        prev2 = prev1
        prev1 = current
    return prev1
nums = list(map(int, input("Enter house money: ").split()))
print("Maximum money:", rob(nums))
'-----------------------------------------------------------------------'

# 43. Find Euler Path 
def findEulerPath(n, edges):
    graph = [[] for _ in range(n)]
    degree = [0] * n

    # Build graph
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

        degree[u] += 1
        degree[v] += 1

    print("Degrees of nodes:")
    for i in range(n):
        print(f"Node {i}: {degree[i]}")

    # Find odd degree nodes
    odd = [i for i in range(n) if degree[i] % 2 != 0]

    print("Odd degree nodes:", odd)

    # Find starting node
    start = next((i for i in range(n) if degree[i] > 0), 0)

    if len(odd) not in (0, 2):
        print("Euler Path does not exist")
        return

    if len(odd) == 2:
        start = odd[0]

    # Check connectivity
    visited = set()

    def dfs(node):
        visited.add(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)

    dfs(start)

    for i in range(n):
        if degree[i] > 0 and i not in visited:
            print("Graph is disconnected")
            print("Euler Path does not exist")
            return

    # Hierholzer's Algorithm
    path = []
    used = set()
    def find_path(node):
        while graph[node]:
            neighbor = graph[node].pop()

            edge = tuple(sorted((node, neighbor)))

            if edge not in used:
                used.add(edge)
                find_path(neighbor)

        path.append(node)

    find_path(start)
    path.reverse()

    print("Starting node:", start)
    print("Euler Path:", path)

n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

edges = []

for _ in range(e):
    u, v = map(int, input().split())
    edges.append((u, v))
findEulerPath(n, edges)
'-----------------------------------------------------------------------'

# 44. Rotate Image
def rotate(matrix):
    n = len(matrix)

    # Step 1: Transpose the matrix
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    # Step 2: Reverse each row
    for row in matrix:
        row.reverse()

    return matrix

n = int(input("Enter matrix size: "))
matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)
rotate(matrix)
print("Rotated Matrix:")
for row in matrix:
    print(*row)
'-----------------------------------------------------------------------'

# 45. Climbing Stairs – Count Ways and Print All Patterns
def climbStairs(n):
    result = []

    def backtrack(remaining, path):
        if remaining == 0:
            result.append(path.copy())
            return

        # Take 1 step
        if remaining >= 1:
            path.append(1)
            backtrack(remaining - 1, path)
            path.pop()

        # Take 2 steps
        if remaining >= 2:
            path.append(2)
            backtrack(remaining - 2, path)
            path.pop()

    backtrack(n, [])
    print("Total number of ways:", len(result))
    print("All possible patterns:")
    for pattern in result:
        print(" + ".join(map(str, pattern)), "=", n)

n = int(input("Enter number of stairs: "))
climbStairs(n)
'------------------------------------------------------------------------'

# 46. Filter Characters from a String 
def filterCharacters(target, reference):
    ref_set = set(reference)

    result = ""

    for char in target:
        if char not in ref_set:
            result += char

    return result

target = input("Enter target string: ")
reference = input("Enter reference string: ")
print("Result:", filterCharacters(target, reference))
'------------------------------------------------------------------------'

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
'------------------------------------------------------------------------'

# 49. Cumulative Average Using a Closure Function
def cumulative_average():
    numbers = []

    def calculate(num):
        numbers.append(num)
        avg = sum(numbers) / len(numbers)
        print(avg)

    return calculate
n = int(input())
avg_function = cumulative_average()
for i in range(n):
    num = int(input())
    avg_function(num)
'------------------------------------------------------------------------'

# 50. Remove Elements Greater Than 20 Using Decorator and Filter
def my_decorator(func):
    def wrapper(nums):
        result = func(nums)
        return list(result)
    return wrapper

@my_decorator
def filter_numbers(nums):
    return filter(lambda x: x <= 20, nums)

nums = [5, 10, 23, 40, 8]
print(filter_numbers(nums))
'------------------------------------------------------------------------'

# 51. File and Directory Management Using Python's os and time Modules
import os
import time

# 1. Create nested directories
path = "My_Project/assignments/task1"
os.makedirs(path, exist_ok=True)

# 2. Display current working directory
print("Current Working Directory:", os.getcwd())
print("Byte String Representation:", os.getcwdb())

# 3. Create and write a file
file_path = os.path.join(path, "sample.py")

with open(file_path, "w") as file:
    file.write("print('Python Assignment')")

print("File created successfully")

# 4. Check whether directory exists
print("Directory Exists:", os.path.isdir(path))

# 5. Calculate total file size
total_size = 0

for root, dirs, files in os.walk("My_Project"):
    for filename in files:
        file_name = os.path.join(root, filename)
        total_size += os.path.getsize(file_name)

print("Total File Size:", total_size, "bytes")

# 6. Retrieve file timestamps
access_time = os.path.getatime(file_path)
modify_time = os.path.getmtime(file_path)

print("Access Time:", time.ctime(access_time))
print("Modification Time:", time.ctime(modify_time))

# 7. List directory contents
print("Directory Contents:", os.listdir(path))
'------------------------------------------------------------------------'

# 52. CSV Data Cleaning and JSON File Conversion
import csv
import json

# 1. Store CSV data as a multiline string
csv_data = """name,age,salary,join_date
John,25,50000,2022-01-15
Alice,30,60000,2021-05-20
Bob,,45000,2023-03-10
David,28,Unknown,2022-08-12
Emma,abc,55000,2020-11-05
Peter,35,70000,2021-09-18
"""

# 2. Split CSV data into lines
lines = csv_data.splitlines()

# 3. Read records using DictReader
reader = csv.DictReader(lines)

# 4. Create an empty list
cleaned_records = []
for row in reader:
    # Remove whitespace
    name = row["name"].strip()
    age = row["age"].strip()
    salary = row["salary"].strip()
    join_date = row["join_date"].strip()

    # 5. Skip missing or invalid values
    if not age or not salary or salary == "Unknown":
        continue

    try:
        # 6. Convert data types
        age = int(age)
        salary = float(salary)

    except ValueError:
        continue

    # 7. Reconstruct the schema
    employee = {
        "name": name,
        "age": age,
        "salary": salary,
        "join_date": join_date
    }

    # 8. Store valid records
    cleaned_records.append(employee)

# 9. Write cleaned data into JSON file
with open("cleaned_data.json", "w") as file:
    json.dump(cleaned_records, file, indent=2)
print("Cleaned records:")
print(json.dumps(cleaned_records, indent=2))
print("\nJSON file created successfully!")
'-------------------------------------------------------------------------'

# 53. Longest Substring Without Repeating Characters Using Sliding Window Techniqu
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
'------------------------------------------------------------------------'

# 54. Generator Function to Extract Vowels from a Given Name 
def getvowels(name):
    vowels = "aeiouAEIOU"

    for ch in name:
        if ch in vowels:
            yield ch

name = input("Enter your name: ")
for vowel in getvowels(name):
    print(vowel)
'------------------------------------------------------------------------'

# 55. Create a User-Defined Iterator to Generate a Sequence of Decimal Values 
class NumberIterator:

    def __init__(self, start, stop, step):
        self.start = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):
        if self.start <= self.stop:
            value = self.start
            self.start += self.step
            return round(value, 2)
        else:
            raise StopIteration

numbers = NumberIterator(0.0, 1.0, 0.25)
for num in numbers:
    print(num)
'------------------------------------------------------------------------'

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
'------------------------------------------------------------------------'

# 57. Student Performance Analyzer 
# Use multiple standard-library modules to build a small student performance analyzer. 
import random
import datetime
from collections import Counter
from functools import reduce

students = {
    "Tarun": [82, 91, 78],
    "Karthik": [65, 72, 68],
    "Chadrika": [91, 95, 89],
    "Trisha": [76, 81, 79],
    "Atul": [88, 84, 92]
}

# 1. Calculate each student's average
averages = {}

for name, marks in students.items():
    averages[name] = sum(marks) / len(marks)

print("Student Averages:")

for name, avg in averages.items():
    print(name, ":", round(avg, 2))

# 2. Find highest average
topper = max(averages, key=averages.get)

print("\nHighest Average:", topper)
print("Average Marks:", round(averages[topper], 2))

# 3. Randomly select one student
selected = random.choice(list(students.keys()))

print("\nRandom Student:", selected)

# 4. Display current date
print("\nCurrent Date:", datetime.date.today())

# 5. Classify grades using Counter
grades = []

for avg in averages.values():
    if avg >= 90:
        grades.append("A")
    elif avg >= 80:
        grades.append("B")
    elif avg >= 70:
        grades.append("C")
    else:
        grades.append("D")

grade_count = Counter(grades)

print("\nGrade Classification:", grade_count)

# 6. Calculate total marks using reduce()
all_marks = []
for marks in students.values():
    all_marks.extend(marks)
total = reduce(lambda x, y: x + y, all_marks)
print("\nTotal Marks:", total)
'------------------------------------------------------------------------'

# 59. Student Marks Management System 
class InvalidMarksError(Exception):
    pass
while True:
    try:
        # Accept student details
        name = input("Enter student name: ")

        # Validate name using assert
        assert name.strip() != "", "Student name cannot be empty"

        marks = float(input("Enter student marks: "))

        # Validate marks
        if marks < 0 or marks > 100:
            raise InvalidMarksError("Marks must be between 0 and 100")

        # Store valid records in file
        with open("student_records.txt", "a") as file:
            file.write(f"Name: {name}, Marks: {marks}\n")

        print("Student record saved successfully!")

    except AssertionError as e:
        print("Error:", e)

    except ValueError:
        print("Error: Marks must be numeric")

    except InvalidMarksError as e:
        print("Error:", e)

    finally:
        print("Record processing completed.")

    # Ask whether to continue
    choice = input("Do you want to enter another record? (yes/no): ")

    if choice.lower() != "yes":
        break
print("Student Marks Management System closed.")
'------------------------------------------------------------------------'

# 61. Precious Metal Loan Management Using Exception Handling
def calculate_interest(metal, purity, amount, tenure):

    # Define interest rates
    rates = {
        "gold": {18: 10, 22: 8, 24: 7},
        "silver": {925: 12, 950: 11, 999: 10},
        "platinum": {900: 9, 950: 8, 999: 7}
    }

    metal = metal.lower()

    # Validate metal type
    if metal not in rates:
        raise ValueError("Invalid metal type")

    # Validate purity
    if purity not in rates[metal]:
        raise ValueError("Invalid purity value")

    # Calculate simple interest
    rate = rates[metal][purity]
    interest = (amount * rate * tenure) / 100

    return interest

try:
    metal = input("Enter metal type: ")
    purity = int(input("Enter purity: "))
    amount = float(input("Enter loan amount: "))
    tenure = int(input("Enter loan tenure in years: "))

    interest = calculate_interest(
        metal, purity, amount, tenure
    )

except TypeError as e:
    print("Type Error:", e)

except ValueError as e:
    print("Value Error:", e)

else:
    print("Loan Amount:", amount)
    print("Interest Amount:", interest)
    print("Total Amount:", amount + interest)

finally:
    print("Loan processing completed.")
'------------------------------------------------------------------------'

# 62. Rat in a Maze Using Backtracking
def solve_maze(maze, n):
    solution = [[0] * n for _ in range(n)]

    def is_safe(x, y):
        return (0 <= x < n and
                0 <= y < n and
                maze[x][y] == 1 and
                solution[x][y] == 0)

    def solve(x, y):
        # Check destination
        if x == n - 1 and y == n - 1:
            solution[x][y] = 1
            return True

        if is_safe(x, y):

            # Mark current cell
            solution[x][y] = 1

            # Move Down
            if solve(x + 1, y):
                return True

            # Move Right
            if solve(x, y + 1):
                return True

            # Move Up
            if solve(x - 1, y):
                return True

            # Move Left
            if solve(x, y - 1):
                return True

            # Backtrack
            solution[x][y] = 0

        return False

    if maze[0][0] == 0 or maze[n-1][n-1] == 0:
        print("No valid path exists")
        return

    if solve(0, 0):
        print("Solution Path:")

        for row in solution:
            print(*row)
    else:
        print("No valid path exists")

maze = [
    [1, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 1, 0, 0],
    [1, 1, 1, 1]
]
n = len(maze)
solve_maze(maze, n)
'------------------------------------------------------------------------'

# 63. Debugging a Coin-Toss Game
import random

# Get player's prediction
guess = input("Enter your prediction (heads/tails): ").lower()
# Generate random coin toss
toss = random.choice(["heads", "tails"])
# Debugging breakpoint
breakpoint()
# Compare prediction with toss result
if guess == toss:
    result = "You Win!"
else:
    result = "You Lose!"

print("Your Guess:", guess)
print("Coin Toss:", toss)
print("Result:", result)
'------------------------------------------------------------------------'

# 64. Create a Printer Class and Three Printer Objects
class Printer:
    def __init__(self, print_capacity, color_type, printer_type):
        self.print_capacity = print_capacity
        self.color_type = color_type
        self.printer_type = printer_type

# Creating three printer objects
printer1 = Printer(20, "Color", "Inkjet")
printer2 = Printer(30, "Mono", "Laser")
printer3 = Printer(15, "Color", "Multifunction")

# Display printer details and object identities
printers = [printer1, printer2, printer3]
for i, printer in enumerate(printers, start=1):
    print(f"\nPrinter {i} Details:")
    print("Print Capacity:", printer.print_capacity, "pages per minute")
    print("Color Type:", printer.color_type)
    print("Printer Type:", printer.printer_type)
    print("Object Identity:", id(printer))
'------------------------------------------------------------------------'

# 65. Create a MovieTicket class with a constructor accepting
class MovieTicket:
    def __init__(self, movie_name, theatre, seat_number):
        self.movie_name = movie_name
        self.theatre = theatre
        self.seat_number = seat_number

    def display(self):
        print("Movie Name:", self.movie_name)
        print("Theatre:", self.theatre)
        print("Seat Number:", self.seat_number)
        print()

# Create three ticket objects
ticket1 = MovieTicket("Avengers", "PVR Cinemas", "A1")
ticket2 = MovieTicket("Leo", "INOX", "B5")
ticket3 = MovieTicket("Kantara", "Cinepolis", "C3")

# Display ticket details
ticket1.display()
ticket2.display()
ticket3.display()