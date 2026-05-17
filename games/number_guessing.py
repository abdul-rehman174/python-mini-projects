"""Guess the secret number in a limited number of attempts."""
import random

DIFFICULTY = {"easy": 10, "hard": 5}


def main():
    secret = random.randint(1, 100)

    level = input("Choose difficulty — 'easy' (10 attempts) or 'hard' (5 attempts): ").lower().strip()
    if level not in DIFFICULTY:
        print("Invalid difficulty.")
        return

    attempts_left = DIFFICULTY[level]
    print(f"\nI'm thinking of a number between 1 and 100. You have {attempts_left} attempts.\n")

    while attempts_left > 0:
        try:
            guess = int(input(f"Attempts left: {attempts_left}. Your guess: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if guess == secret:
            print(f"You got it! The number was {secret}.")
            return

        print("Too high." if guess > secret else "Too low.")
        attempts_left -= 1

    print(f"\nOut of attempts. The number was {secret}. Better luck next time!")


if __name__ == "__main__":
    main()
