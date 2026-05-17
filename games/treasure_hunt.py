"""Mini treasure-hunt — pick a cell on a 3x3 grid and mark it with an X."""

GRID_SIZE = 3


def render(grid):
    for row in grid:
        print(" ".join(row))


def main():
    grid = [["[ ]" for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
    render(grid)

    position = input(f"\nWhere do you want to dig? (e.g. '23' for column 2, row 3): ").strip()
    if len(position) != 2 or not position.isdigit():
        print("Please enter two digits, e.g. '23'.")
        return

    column = int(position[0])
    row = int(position[1])

    if not (1 <= column <= GRID_SIZE and 1 <= row <= GRID_SIZE):
        print(f"Coordinates must be between 1 and {GRID_SIZE}.")
        return

    grid[row - 1][column - 1] = " X "
    print()
    render(grid)


if __name__ == "__main__":
    main()
