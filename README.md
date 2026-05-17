# Python Mini Projects

A collection of small, self-contained Python projects — games, calculators, utilities, and OOP examples. Each script is standalone, runs with no external dependencies, and uses standard library only.

## Project Structure

```
.
├── games/
│   ├── blackjack.py             # Blackjack against the dealer
│   ├── hangman.py               # Classic Hangman with lives counter
│   ├── higher_lower.py          # "Higher or Lower" follower-count game
│   ├── higher_lower_data.py     # Data file for higher_lower
│   ├── number_guessing.py       # Number-guessing game with easy/hard modes
│   ├── rock_paper_scissors.py   # Rock, Paper, Scissors vs. computer
│   ├── secret_auction.py        # Silent auction — highest bidder wins
│   └── treasure_hunt.py         # Pick a cell on a 3x3 grid
│
├── calculators/
│   ├── basic_calculator.py      # Four-function calculator with chained ops
│   ├── love_calculator.py       # Toy compatibility score
│   ├── pizza_bill.py            # Pizza order total
│   └── tip_splitter.py          # Randomly pick who pays
│
├── utilities/
│   ├── caesar_cipher.py         # Encode/decode messages with shift cipher
│   ├── fizzbuzz.py              # Classic FizzBuzz
│   ├── leap_year.py             # Check whether a year is a leap year
│   └── password_generator.py    # Generate random shuffled passwords
│
└── oop/
    ├── bank_account.py          # Account class with credit/debit
    └── bike_rental.py           # Bike-rental shop with inventory management
```

## Requirements

- Python 3.8+
- No external dependencies (standard library only)

## How to Run

Each script is standalone. From the repo root:

```bash
python games/blackjack.py
python calculators/basic_calculator.py
python utilities/password_generator.py
python oop/bike_rental.py
```

For `higher_lower.py`, run it from inside the `games/` folder so the data import resolves:

```bash
cd games && python higher_lower.py
```

## Highlights

- Every script has a `main()` function and `if __name__ == "__main__"` guard
- Input is validated — no uncaught `ValueError` from bad input
- ASCII art and game data are kept inline or in dedicated modules, never global state
- `caesar_cipher.py` handles wrap-around (shifts > 26) and preserves spaces/punctuation
- `hangman.py` includes lives counter, wrong-guess display, and ASCII gallows
- `password_generator.py` shuffles characters so the password isn't predictable in structure

## Notes

These started as small learning exercises while working through Python fundamentals. They've been cleaned up and consolidated into a single repo with consistent structure — function-scoped logic, no globals, basic input validation, and clear naming.
