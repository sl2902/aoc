# https://adventofcode.com/2026/day/10
from aocd import get_data


from collections import deque
import heapq
import math


def parse_regions(data: str) -> list[list[str]]:
    regions = []
    for block in data.strip().split("\n\n"):
        lines = [line.rstrip() for line in block.splitlines() if line.strip()]
        if lines:
            regions.append(lines)
    return regions


def precompute_shelter_dists(
    grid: list[str], shelters: set[tuple[int, int]]
) -> dict[tuple[int, int], int]:
    rows, cols = len(grid), len(grid[0])
    dist = {s: 0 for s in shelters}
    q = deque(shelters)
    while q:
        r, c = q.popleft()
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
                if (nr, nc) not in dist:
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    q.append((nr, nc))
    return dist


def step_simultaneous(
    grid: list[str],
    positions: tuple[tuple[int, int], ...],
    dr: int,
    dc: int,
) -> tuple[tuple[int, int], ...]:
    rows, cols = len(grid), len(grid[0])
    targets = []
    for r, c in positions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
            targets.append((nr, nc))
        else:
            targets.append((r, c))

    # Iteratively cancel moves that collide with a stationary robot
    # or two robots trying to occupy the same destination cell.
    moved = [targets[i] != positions[i] for i in range(len(positions))]
    changed = True
    while changed:
        changed = False
        final_pos = [targets[i] if moved[i] else positions[i] for i in range(len(positions))]
        counts: dict[tuple[int, int], int] = {}
        for p in final_pos:
            counts[p] = counts.get(p, 0) + 1
        for i in range(len(positions)):
            if moved[i] and counts[targets[i]] > 1:
                moved[i] = False
                changed = True

    final_pos = [targets[i] if moved[i] else positions[i] for i in range(len(positions))]
    return tuple(sorted(final_pos))


def min_broadcast_steps(grid: list[str]) -> int:
    rows, cols = len(grid), len(grid[0])
    start = tuple(
        sorted(
            (r, c)
            for r in range(rows)
            for c in range(cols)
            if grid[r][c] == "@"
        )
    )
    shelters = {
        (r, c)
        for r in range(rows)
        for c in range(cols)
        if grid[r][c] == "S"
    }
    dist_map = precompute_shelter_dists(grid, shelters)

    def h(state: tuple[tuple[int, int], ...]) -> int:
        return max(dist_map.get(p, 10**9) for p in state)

    pq = [(h(start), 0, start)]
    best = {start: 0}

    while pq:
        _, g, state = heapq.heappop(pq)
        if g > best.get(state, 10**9):
            continue
        if all(p in shelters for p in state) and len(set(state)) == len(state):
            return g

        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nxt = step_simultaneous(grid, state, dr, dc)
            ng = g + 1
            if ng < best.get(nxt, 10**9):
                best[nxt] = ng
                heapq.heappush(pq, (ng + h(nxt), ng, nxt))

    raise ValueError("No valid broadcast sequence found")


def solve_part2(data: str) -> int:
    return math.prod(min_broadcast_steps(region) for region in parse_regions(data))

if __name__ == "__main__":
    data = get_data(day=10, year=2026)
    print(solve_part2(data))