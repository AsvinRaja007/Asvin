
import random

print("Welcome to Number Guessing Game!")

number = random.randint(1, 10)

guess = int(input("Guess a number between 1 and 10: "))

if guess == number:
    print("Congratulations! You won!")
else:
    print("Sorry! You lost.")
    print("The correct number was:", number)
