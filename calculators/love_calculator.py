"""Toy love-compatibility calculator — counts letters from 'true' and 'love'."""


def love_score(name1, name2):
    combined = (name1 + name2).lower()
    true = sum(combined.count(c) for c in "true")
    love = sum(combined.count(c) for c in "love")
    return int(f"{true}{love}")


def describe(score):
    if score < 10:
        return "Go your separate ways."
    if 40 <= score <= 50:
        return "You're alright together."
    if score > 70:
        return "Soulmates!"
    return "It's complicated."


def main():
    name1 = input("Your name: ").strip()
    name2 = input("Their name: ").strip()

    if not name1 or not name2:
        print("Both names are required.")
        return

    score = love_score(name1, name2)
    print(f"\nYour love score is {score} — {describe(score)}")


if __name__ == "__main__":
    main()
