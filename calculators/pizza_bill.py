"""Pizza bill calculator — size, pepperoni, and extra cheese."""

BASE_PRICES = {"S": 15, "M": 20, "L": 25}
PEPPERONI_PRICES = {"S": 2, "M": 3, "L": 3}
EXTRA_CHEESE_PRICE = 1


def main():
    size = input("Size (S, M, L): ").upper().strip()
    if size not in BASE_PRICES:
        print("Invalid size.")
        return

    pepperoni = input("Add pepperoni? (y/n): ").lower().strip() == "y"
    extra_cheese = input("Extra cheese? (y/n): ").lower().strip() == "y"

    bill = BASE_PRICES[size]
    if pepperoni:
        bill += PEPPERONI_PRICES[size]
    if extra_cheese:
        bill += EXTRA_CHEESE_PRICE

    print(f"\nYour total bill is ${bill}.")


if __name__ == "__main__":
    main()
