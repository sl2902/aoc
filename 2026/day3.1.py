# https://adventofcode.com/2026/day/3
from aocd import get_data

def foggy_forest(data):
    grid = [row for row in data.strip().splitlines()]
    rows, cols = len(grid), len(grid[0])
    trees = {(r, c) for r in range(rows) for c in range(cols) if grid[r][c] == "#"}

    total = 0
    for r, c in trees:
        max_s = min(rows - 1 - r, cols - 1 - c)
        for s in range(1, max_s + 1):
            if (r + s, c) in trees and (r, c + s) in trees and (r + s, c + s) in trees:
                total += 1
    return total


if __name__ == "__main__":
    data = get_data(day=3, year=2026)
    # data = """
    # #.#.#
    # .....
    # #.#.#
    # .....
    # #.#.#
    # """
    print(foggy_forest(data))

