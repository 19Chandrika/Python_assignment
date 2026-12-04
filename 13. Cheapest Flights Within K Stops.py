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