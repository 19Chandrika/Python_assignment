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