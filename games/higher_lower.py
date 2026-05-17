"""Higher or Lower — guess which of two accounts has more followers."""
import os
import random
from higher_lower_data import DATA

LOGO = r"""
    __  ___       __
   / / / (_)___ _/ /_  ___  _____
  / /_/ / / __ `/ __ \/ _ \/ ___/
 / __  / / /_/ / / / /  __/ /
/_/ /_/_/\__, /_/ /_/\___/_/
   / /  /____/_      _____  _____
  / /   / __ \ | /| / / _ \/ ___/
 / /___/ /_/ / |/ |/ /  __/ /
/_____/\____/|__/|__/\___/_/
"""

VS = r"""
 _    __
| |  / /____
| | / / ___/
| |/ (__  )
|___/____(_)
"""


def random_account():
    return random.choice(DATA)


def format_account(account):
    return f"{account['name']}, a {account['description']}, from {account['country']}"


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def main():
    print(LOGO)
    score = 0
    account_a = random_account()
    account_b = random_account()

    while True:
        while account_b == account_a:
            account_b = random_account()

        print(f"Compare A: {format_account(account_a)}.")
        print(VS)
        print(f"Against B: {format_account(account_b)}.")

        guess = input("Who has more followers? Type 'A' or 'B': ").lower().strip()
        if guess not in ("a", "b"):
            print("Please type 'A' or 'B'.\n")
            continue

        correct = (
            (guess == "a" and account_a["follower_count"] > account_b["follower_count"]) or
            (guess == "b" and account_b["follower_count"] > account_a["follower_count"])
        )

        clear_screen()
        print(LOGO)

        if correct:
            score += 1
            print(f"Correct! Current score: {score}.\n")
            account_a = account_b
            account_b = random_account()
        else:
            print(f"Wrong. Final score: {score}.")
            break


if __name__ == "__main__":
    main()
