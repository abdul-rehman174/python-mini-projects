"""Caesar cipher — encode or decode a message by shifting letters."""
import string

ALPHABET = string.ascii_lowercase


def caesar(text, shift, direction):
    if direction == "decode":
        shift = -shift
    result = []
    for char in text:
        if char.lower() in ALPHABET:
            is_upper = char.isupper()
            index = (ALPHABET.index(char.lower()) + shift) % len(ALPHABET)
            shifted = ALPHABET[index]
            result.append(shifted.upper() if is_upper else shifted)
        else:
            result.append(char)
    return "".join(result)


def main():
    direction = input("Type 'encode' to encode or 'decode' to decode: ").lower().strip()
    if direction not in ("encode", "decode"):
        print("Direction must be 'encode' or 'decode'.")
        return

    text = input("Your message: ")
    try:
        shift = int(input("Shift amount: "))
    except ValueError:
        print("Shift must be a whole number.")
        return

    print(f"\nResult: {caesar(text, shift, direction)}")


if __name__ == "__main__":
    main()
