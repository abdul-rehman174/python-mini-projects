"""Bike rental shop — class-based inventory management."""

RENT_PER_BIKE = 50


class BikeShop:
    def __init__(self, total_stock, rent_per_bike):
        self.total_stock = total_stock
        self.rent_per_bike = rent_per_bike

    def show_stock(self):
        print(f"Available bikes: {self.total_stock}")

    def rent(self, quantity):
        if quantity <= 0:
            print("Please enter a positive quantity.")
            return 0
        if quantity > self.total_stock:
            print(f"Sorry, we only have {self.total_stock} bikes available.")
            return 0
        self.total_stock -= quantity
        return quantity * self.rent_per_bike


MENU = """
1 - Show available stock
2 - Rent bikes (Rs {rent} each)
3 - Exit
Your choice: """


def main():
    shop = BikeShop(total_stock=100, rent_per_bike=RENT_PER_BIKE)

    while True:
        try:
            choice = int(input(MENU.format(rent=RENT_PER_BIKE)))
        except ValueError:
            print("Please enter 1, 2, or 3.")
            continue

        if choice == 1:
            shop.show_stock()
        elif choice == 2:
            try:
                quantity = int(input("How many bikes do you want to rent? "))
            except ValueError:
                print("Please enter a whole number.")
                continue
            cost = shop.rent(quantity)
            if cost:
                print(f"Total cost: Rs {cost}")
        elif choice == 3:
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
