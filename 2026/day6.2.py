# https://adventofcode.com/2026/day/6
from aocd import get_data
import math

import math


def parse_graph(lines: list[str]) -> dict[int, set[int]]:
    adj: dict[int, set[int]] = {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        left, right = line.split("-")
        u = int(left)
        adj.setdefault(u, set())
        for v_str in right.split(","):
            v = int(v_str)
            adj.setdefault(v, set())
            adj[u].add(v)
            adj[v].add(u)
    return adj


def reconstruct_grid(adj: dict[int, set[int]]) -> dict[int, tuple[int, int]]:
    n = math.isqrt(len(adj))
    grid = [[0] * n for _ in range(n)]
    placed: set[int] = set()

    # 1. Pick any corner (degree 2) for (0, 0)
    corner = next(node for node, nbrs in adj.items() if len(nbrs) == 2)
    n1, n2 = adj[corner]

    grid[0][0] = corner
    grid[0][1] = n1
    grid[1][0] = n2
    placed.update((corner, n1, n2))

    # 2. Fill the rest of row 0 along the top border (degree <= 3)
    for c in range(2, n):
        prev = grid[0][c - 1]
        nxt = next(
            nb for nb in adj[prev] if nb not in placed and len(adj[nb]) <= 3
        )
        grid[0][c] = nxt
        placed.add(nxt)

    # 3. Fill remaining rows: (r, c) is the unique unplaced neighbor
    #    shared by (r-1, c) above it and (r, c-1) to its left
    for r in range(1, n):
        if r >= 2:
            above = grid[r - 1][0]
            nxt = next(
                nb for nb in adj[above] if nb not in placed and len(adj[nb]) <= 3
            )
            grid[r][0] = nxt
            placed.add(nxt)

        for c in range(1, n):
            common = (adj[grid[r - 1][c]] & adj[grid[r][c - 1]]) - placed
            nxt = next(iter(common))
            grid[r][c] = nxt
            placed.add(nxt)

    return {grid[r][c]: (r, c) for r in range(n) for c in range(n)}


def find_coord_for_id(
    lines: list[str],
    target_id: int,
    anchors: dict[int, tuple[int, int]],
) -> tuple[int, int]:
    adj = parse_graph(lines)
    pos = reconstruct_grid(adj)

    ids = list(anchors.keys())
    r1, c1 = pos[ids[0]]
    r2, c2 = pos[ids[1]]
    r3, c3 = pos[ids[2]]
    x1, y1 = anchors[ids[0]]
    x2, y2 = anchors[ids[1]]
    x3, y3 = anchors[ids[2]]

    dr1, dc1 = r2 - r1, c2 - c1
    dr2, dc2 = r3 - r1, c3 - c1
    det = dr1 * dc2 - dc1 * dr2
    assert det != 0, "Anchor lights are collinear"

    dx1, dx2 = x2 - x1, x3 - x1
    dy1, dy2 = y2 - y1, y3 - y1

    ax = (dx1 * dc2 - dc1 * dx2) / det
    bx = (dr1 * dx2 - dx1 * dr2) / det
    ay = (dy1 * dc2 - dc1 * dy2) / det
    by = (dr1 * dy2 - dy1 * dr2) / det  # fixed

    cx = x1 - ax * r1 - bx * c1
    cy = y1 - ay * r1 - by * c1

    def to_xy(r: int, c: int) -> tuple[int, int]:
        return (round(ax * r + bx * c + cx), round(ay * r + by * c + cy))

    # Sanity check: all 3 anchors must match exactly
    for light_id, expected in anchors.items():
        actual = to_xy(*pos[light_id])
        assert actual == expected, f"Mismatch for {light_id}: {actual} != {expected}"

    # Sanity check: coefficients must be exact rigid grid rotation/flip (-1, 0, or 1)
    print(f"ax={ax}, bx={bx}, ay={ay}, by={by}, offset=({cx}, {cy})")

    return to_xy(*pos[target_id])

if __name__ == "__main__":
    data = get_data(day=6, year=2026)
    # data = """7-8
    #         6-9,8
    #         1-4,6
    #         5-7,6,2
    #         9-2,4
    #         3-1
    #         8-3"""
    anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    lines = data.strip().splitlines()
    print(find_coord_for_id(lines, 2026, anchors))