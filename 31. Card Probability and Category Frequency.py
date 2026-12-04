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