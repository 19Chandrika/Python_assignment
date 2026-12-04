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