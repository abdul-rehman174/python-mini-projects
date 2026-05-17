"""Silent auction — collect bids and reveal the highest at the end."""
import os

LOGO = r"""
                         ___________
                         \         /
                          )_______(
                          |"""""""|_.-._,.---------.,_.-._
                          |       | | |               | | ''-.
                          |       |_| |_             _| |_..-'
                          |_______| '-' `'---------'` '-'
                          )"""""""(
                         /_________\
                         `'-------'`
                       .-------------.
                      /_______________\
"""


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def find_highest_bidder(bids):
    winner = max(bids, key=bids.get)
    return winner, bids[winner]


def main():
    print(LOGO)
    print("Welcome to the secret auction.\n")

    bids = {}
    while True:
        name = input("Your name: ").strip()
        try:
            bid = int(input("Your bid: $"))
        except ValueError:
            print("Bid must be a whole number. Try again.\n")
            continue
        bids[name] = bid

        more = input("Are there other bidders? (yes/no): ").lower().strip()
        if more == "no":
            break
        clear_screen()
        print(LOGO)

    if not bids:
        print("No bids placed.")
        return

    winner, amount = find_highest_bidder(bids)
    print(f"\nThe winner is {winner} with a bid of ${amount}.")


if __name__ == "__main__":
    main()
