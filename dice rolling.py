
import random

print("🎲 Welcome to the Dice Rolling Game!")

while True:
    input("Press Enter to roll the dice...")

    dice = random.randint(1, 8)

    print("You rolled:", dice)

    choice = input("Roll again? (yes/no): ")

    if choice.lower() != "yes":
        print("Thanks for playing!")
        break
