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