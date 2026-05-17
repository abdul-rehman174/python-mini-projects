"""Randomly pick one person from a group to pay the bill."""
import random


def main():
    raw = input("Enter names separated by commas: ").strip()
    names = [name.strip() for name in raw.split(",") if name.strip()]

    if not names:
        print("No names provided.")
        return

    chosen = random.choice(names)
    print(f"\n{chosen} pays the bill!")


if __name__ == "__main__":
    main()
