# https://adventofcode.com/2026/day/3
from aocd import get_data

def foggy_forest(data):
    grid = [row for row in data.strip().splitlines()]
    rows, cols = len(grid), len(grid[0])
    trees = {(r, c) for r in range(rows) for c in range(cols) if grid[r][c] == "#"}


    total = 0
    for i, (r1, c1) in enumerate(trees):
        for j, (r2, c2) in enumerate(trees):
            if i == j:
                continue
            dr = r2 - r1
            dc = c2 - c1
            # rotate 90 degrees clockwise to get the other two corners of the square
            c3 = (r1 - dc, c1 + dr)
            c4 = (r2 - dc, c2 + dr)
            if c3 in trees and c4 in trees:
                total += 1
    return total // 4  # Each square is counted 4 times (once for each


if __name__ == "__main__":
    data = get_data(day=3, year=2026)
    # data = """
    #     .#...
    #     ....#
    #     .....
    #     #....
    #     ...#.
    # """
    print(foggy_forest(data))