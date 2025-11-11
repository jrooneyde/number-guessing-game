# number_guessing_game.py
import random

print("Welcome to Number Guessing Game!")

while True:
    # Choose difficulty
    level = input("\nChoose: easy / medium / hard: ").lower()
    if level == "easy":
        max_num, max_tries = 50, 10
    elif level == "hard":
        max_num, max_tries = 200, 5
    else:
        max_num, max_tries = 100, 7

    secret = random.randint(1, max_num)
    tries = 0

    print(f"\nI'm thinking of a number from 1 to {max_num}. You have {max_tries} tries.")

    while tries < max_tries:
        try:
            guess = int(input(f"Guess {tries+1}/{max_tries}: "))
        except ValueError:
            print("Enter a number!")
            continue

        tries += 1
        if guess == secret:
            print(f"Correct! You got it in {tries} tries!")
            break
        elif guess < secret:
            print("Too low!")
        else:
            print("Too high!")
    else:
        print(f"Game Over! The number was {secret}")

    if input("\nPlay again? (y/n): ").lower() != 'y':
        print("Thanks for playing!")
        break