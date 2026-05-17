"""Four-function calculator with chained operations."""

CALCULATOR_ART = r"""
 _____________________
|  _________________  |
| |              0. | |
| |_________________| |
|  ___ ___ ___   ___  |
| | 7 | 8 | 9 | | + | |
| |___|___|___| |___| |
| | 4 | 5 | 6 | | - | |
| |___|___|___| |___| |
| | 1 | 2 | 3 | | x | |
| |___|___|___| |___| |
| | . | 0 | = | | / | |
| |___|___|___| |___| |
|_____________________|
"""


def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b): return a / b


OPERATIONS = {"+": add, "-": subtract, "*": multiply, "/": divide}


def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def main():
    print(CALCULATOR_ART)
    current = read_number("First number: ")

    while True:
        print("Available operations:", " ".join(OPERATIONS.keys()))
        symbol = input("Pick an operation: ").strip()
        if symbol not in OPERATIONS:
            print("Unknown operation. Try again.\n")
            continue

        next_num = read_number("Next number: ")
        if symbol == "/" and next_num == 0:
            print("Cannot divide by zero. Try a different operation.\n")
            continue

        result = OPERATIONS[symbol](current, next_num)
        print(f"{current} {symbol} {next_num} = {result}\n")
        current = result

        choice = input("Continue with this result (y), start over (n), or quit (q)? ").lower().strip()
        if choice == "q":
            break
        if choice == "n":
            current = read_number("First number: ")


if __name__ == "__main__":
    main()
