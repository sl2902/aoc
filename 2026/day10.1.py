# https://adventofcode.com/2026/day/10
from aocd import get_data

from collections import deque
import math


def parse_regions(data: str) -> list[list[str]]:
    regions = []
    for block in data.strip().split("\n\n"):
        lines = [line.rstrip() for line in block.splitlines() if line.strip()]
        if lines:
            regions.append(lines)
    return regions


def shortest_dist_to_any_shelter(
    grid: list[str],
    start: tuple[int, int],
    shelters: set[tuple[int, int]],
) -> int:
    rows, cols = len(grid), len(grid[0])
    q = deque([(start[0], start[1], 0)])
    seen = {start}

    while q:
        r, c, d = q.popleft()
        if (r, c) in shelters:
            return d
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and grid[nr][nc] != "#"
                and (nr, nc) not in seen
            ):
                seen.add((nr, nc))
                q.append((nr, nc, d + 1))
    raise ValueError(f"No shelter reachable from {start}")


def solve_part1(data: str, robot_char: str = "@", shelter_char: str = "S") -> int:
    region_totals = []
    for grid in parse_regions(data):
        rows, cols = len(grid), len(grid[0])
        robots = [
            (r, c)
            for r in range(rows)
            for c in range(cols)
            if grid[r][c] == robot_char
        ]
        shelters = {
            (r, c)
            for r in range(rows)
            for c in range(cols)
            if grid[r][c] == shelter_char
        }
        total = sum(shortest_dist_to_any_shelter(grid, pos, shelters) for pos in robots)
        region_totals.append(total)
    return math.prod(region_totals)


if __name__ == "__main__":
    data = get_data(day=10, year=2026)
    print(solve_part1(data))