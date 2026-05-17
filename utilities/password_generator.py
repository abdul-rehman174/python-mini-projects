"""Generate a random password mixing letters, numbers, and symbols."""
import random
import string

SYMBOLS = "!@#$%^&*()"


def generate_password(letters, numbers, symbols):
    chars = (
        random.choices(string.ascii_letters, k=letters)
        + random.choices(string.digits, k=numbers)
        + random.choices(SYMBOLS, k=symbols)
    )
    random.shuffle(chars)
    return "".join(chars)


def read_count(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("Please enter a non-negative number.")
                continue
            return value
        except ValueError:
            print("Please enter a whole number.")


def main():
    print("Welcome to the password generator.\n")
    letters = read_count("How many letters? ")
    symbols = read_count("How many symbols? ")
    numbers = read_count("How many numbers? ")

    if letters + symbols + numbers == 0:
        print("Password length must be at least 1.")
        return

    print(f"\nYour password: {generate_password(letters, numbers, symbols)}")


if __name__ == "__main__":
    main()
