# https://adventofcode.com/2026/day/9
from aocd import get_data

# Which directions each tile connects to
DIRS = {
    "|": {"N", "S"},
    "-": {"E", "W"},
    "F": {"S", "E"},
    "7": {"S", "W"},
    "L": {"N", "E"},
    "J": {"N", "W"},
}

BASE_TIME = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

OFFSETS = {
    "N": (-1, 0, "S"),
    "S": (1, 0, "N"),
    "W": (0, -1, "E"),
    "E": (0, 1, "W"),
}


def solve_mainboard(data: str) -> int:
    grid = [list(line.strip()) for line in data.strip().splitlines() if line.strip()]
    rows, cols = len(grid), len(grid[0])

    changed = True
    while changed:
        changed = False
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != ".":
                    continue

                must = set()
                cannot = set()

                for d, (dr, dc, opp) in OFFSETS.items():
                    nr, nc = r + dr, c + dc
                    if not (0 <= nr < rows and 0 <= nc < cols) or grid[nr][nc] == "#":
                        cannot.add(d)
                    elif grid[nr][nc] in DIRS:
                        if opp in DIRS[grid[nr][nc]]:
                            must.add(d)
                        else:
                            cannot.add(d)

                # Keep shapes that include all `must` and no `cannot` directions
                candidates = [
                    ch for ch, conns in DIRS.items()
                    if must <= conns and not (cannot & conns)
                ]

                if len(candidates) == 1:
                    grid[r][c] = candidates[0]
                    changed = True

    total = 0
    for r in range(rows):
        for c in range(cols):
            ch = grid[r][c]
            if ch in BASE_TIME:
                factor = 1 + r + 1000 * c
                total += BASE_TIME[ch] * factor

    return total

if __name__ == "__main__":
    data = get_data(day=9, year=2026)
    # data = """Seed: abcde
    #         Password start: 60
    #         Password length: 8"""
    print(solve_mainboard(data))