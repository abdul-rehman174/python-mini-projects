"""Check whether a given year is a leap year."""


def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def main():
    try:
        year = int(input("Enter a year: "))
    except ValueError:
        print("Please enter a valid year.")
        return

    label = "is a leap year" if is_leap_year(year) else "is not a leap year"
    print(f"{year} {label}.")


if __name__ == "__main__":
    main()
