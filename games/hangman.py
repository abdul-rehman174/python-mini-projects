"""Classic Hangman — guess the word before you run out of lives."""
import random

WORD_LIST = [
    "python", "developer", "github", "function", "variable",
    "algorithm", "keyboard", "library", "module", "iterator",
]

STAGES = [
    r"""
       -----
       |   |
       |   O
       |  /|\
       |  / \
       |
    --------
    """,
    r"""
       -----
       |   |
       |   O
       |  /|\
       |  /
       |
    --------
    """,
    r"""
       -----
       |   |
       |   O
       |  /|\
       |
       |
    --------
    """,
    r"""
       -----
       |   |
       |   O
       |  /|
       |
       |
    --------
    """,
    r"""
       -----
       |   |
       |   O
       |   |
       |
       |
    --------
    """,
    r"""
       -----
       |   |
       |   O
       |
       |
       |
    --------
    """,
    r"""
       -----
       |   |
       |
       |
       |
       |
    --------
    """,
]


def main():
    chosen_word = random.choice(WORD_LIST)
    display = ["_"] * len(chosen_word)
    guessed_letters = set()
    lives = len(STAGES) - 1

    print("Welcome to Hangman!")
    print(STAGES[lives])
    print(" ".join(display))

    while lives > 0 and "_" in display:
        guess = input("\nGuess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        if guess in guessed_letters:
            print(f"You already guessed '{guess}'.")
            continue

        guessed_letters.add(guess)

        if guess in chosen_word:
            for i, letter in enumerate(chosen_word):
                if letter == guess:
                    display[i] = guess
            print(f"Good guess!")
        else:
            lives -= 1
            print(f"'{guess}' is not in the word. Lives left: {lives}")

        print(STAGES[lives])
        print(" ".join(display))
        print(f"Guessed letters: {sorted(guessed_letters)}")

    if "_" not in display:
        print(f"\nYou win! The word was '{chosen_word}'.")
    else:
        print(f"\nYou lose. The word was '{chosen_word}'.")


if __name__ == "__main__":
    main()
