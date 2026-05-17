"""Rock, Paper, Scissors against the computer."""
import random

ROCK = r"""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

PAPER = r"""
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
"""

SCISSORS = r"""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

OPTIONS = [("Rock", ROCK), ("Paper", PAPER), ("Scissors", SCISSORS)]


def main():
    raw = input("Choose: 0 = Rock, 1 = Paper, 2 = Scissors: ").strip()
    if raw not in {"0", "1", "2"}:
        print("Invalid choice. Please type 0, 1, or 2.")
        return

    user_choice = int(raw)
    computer_choice = random.randint(0, 2)

    user_name, user_art = OPTIONS[user_choice]
    comp_name, comp_art = OPTIONS[computer_choice]

    print(f"\nYou chose {user_name}:{user_art}")
    print(f"Computer chose {comp_name}:{comp_art}")

    if user_choice == computer_choice:
        print("It's a draw.")
    elif (user_choice - computer_choice) % 3 == 1:
        print("You win!")
    else:
        print("You lose.")


if __name__ == "__main__":
    main()
