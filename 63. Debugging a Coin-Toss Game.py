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