# Number Guessing Game - Codveda Level 1 Task 2
# Professional Version

import random


def get_valid_number(prompt):
    """Get a valid integer from the user."""
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def play_game():
    print("\n===== Welcome to the Number Guessing Game =====")
    print("I have selected a number between 1 and 100.")
    print("You have 7 attempts to guess it.\n")

    secret_number = random.randint(1, 100)
    max_attempts = 7
    attempts = 0

    while attempts < max_attempts:
        guess = get_valid_number("Enter your guess (1-100): ")

        if guess < 1 or guess > 100:
            print("Please guess a number between 1 and 100.\n")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.\n")

        elif guess > secret_number:
            print("Too high! Try again.\n")

        else:
            print(f"🎉 Congratulations! You guessed the number in {attempts} attempts.")
            return

    print(f"❌ Game Over! The correct number was {secret_number}.")


def main():
    while True:
        play_game()
        choice = input("\nDo you want to play again? (yes/no): ").lower()

        if choice != "yes":
            print("Thank you for playing! Goodbye 👋")
            break


if __name__ == "__main__":
    main()
