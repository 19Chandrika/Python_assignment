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