"""Simple command-line Blackjack against the dealer."""
import random

LOGO = r"""
 _     _            _    _            _
| |   | |          | |  (_)          | |
| |__ | | __ _  ___| | ___  __ _  ___| | __
| '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
| |_) | | (_| | (__|   <| | (_| | (__|   <
|_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\
"""

CARDS = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]


def deal_card():
    return random.choice(CARDS)


def calculate_score(hand):
    """Return the score of a hand. 0 represents a Blackjack (21 with 2 cards)."""
    if sum(hand) == 21 and len(hand) == 2:
        return 0
    if 11 in hand and sum(hand) > 21:
        hand.remove(11)
        hand.append(1)
    return sum(hand)


def compare(user_score, dealer_score):
    if user_score == dealer_score:
        return "Draw."
    if dealer_score == 0:
        return "You lose — opponent has Blackjack."
    if user_score == 0:
        return "You win with a Blackjack!"
    if user_score > 21:
        return "You went over. You lose."
    if dealer_score > 21:
        return "Dealer went over. You win!"
    return "You win!" if user_score > dealer_score else "You lose."


def play_round():
    user_hand = [deal_card(), deal_card()]
    dealer_hand = [deal_card(), deal_card()]

    while True:
        user_score = calculate_score(user_hand)
        dealer_score = calculate_score(dealer_hand)
        print(f"Your cards: {user_hand}, current score: {user_score}")
        print(f"Dealer's first card: {dealer_hand[0]}")

        if user_score == 0 or dealer_score == 0 or user_score > 21:
            break
        if input("Type 'y' to draw another card, anything else to stop: ").lower() != "y":
            break
        user_hand.append(deal_card())

    while dealer_score != 0 and dealer_score < 17:
        dealer_hand.append(deal_card())
        dealer_score = calculate_score(dealer_hand)

    print(f"\nYour final hand:   {user_hand}, score: {user_score}")
    print(f"Dealer final hand: {dealer_hand}, score: {dealer_score}")
    print(compare(user_score, dealer_score))


def main():
    print(LOGO)
    while True:
        play_round()
        if input("\nPlay another round? (y/n): ").lower() != "y":
            break


if __name__ == "__main__":
    main()
