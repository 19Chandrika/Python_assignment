#17. Merge Intervals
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