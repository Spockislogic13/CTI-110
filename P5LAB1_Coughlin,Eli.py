# Eli Coughlin
# 12-2-2026
# P5LAB
# This code simulates a customer using a self-checkout machine.

import random


def disperse_change(change):

    change_pennies = int(round(change * 100))

    if change_pennies == 0:
        print("No change")
        return

    dollars = change_pennies // 100
    change_pennies %= 100

    quarters = change_pennies // 25
    change_pennies %= 25

    dimes = change_pennies // 10
    change_pennies %= 10

    nickels = change_pennies // 5
    change_pennies %= 5

    pennies = change_pennies

    print("\nChange breakdown:")

    if dollars > 0:
        print(f"{dollars} Dollar(s)")
    if quarters > 0:
        print(f"{quarters} Quarter(s)")
    if dimes > 0:
        print(f"{dimes} Dime(s)")
    if nickels > 0:
        print(f"{nickels} Nickel(s)")
    if pennies > 0:
        print(f"{pennies} Penny(s)")


def main():

    # Generate a random purchase total
    amount_owed = round(random.uniform(0.01, 100.00), 2)

    print(f"Total owed: ${amount_owed:.2f}")

    # Get cash amount from user
    try:
        cash_given = float(
            input("Enter the amount of cash you will put into the self-checkout: $")
        )
    except ValueError:
        print("Invalid input. Please enter a numeric amount such as 20 or 20.50.")
        return

    # Calculate change
    change_owed = round(cash_given - amount_owed, 2)

    if change_owed < 0:
        print(f"Insufficient payment. You still owe ${abs(change_owed):.2f}")
    else:
        print(f"Change owed: ${change_owed:.2f}")
        disperse_change(change_owed)


main()