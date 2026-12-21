
# https://adventofcode.com/2026/day/12
from aocd import get_data

from collections import deque
import heapq
import re

INF = 10**30
DIRS = ("N", "S", "W", "E")
OFFSETS = {"N": (-1, 0), "S": (1, 0), "W": (0, -1), "E": (0, 1)}
OPP = {"N": "S", "S": "N", "W": "E", "E": "W"}


def parse_schematic(data: str):
    """Return (templates, mundanes) mapping room_char -> list[str]."""
    templates = {}
    mundanes = {}
    blocks = re.split(r'\bRoom\s+"(.)":\s*', data.strip())
    # blocks[0] is preamble; then (name, body) pairs
    for i in range(1, len(blocks), 2):
        name = blocks[i]
        grids = [g.strip().splitlines() for g in blocks[i + 1].strip().split("\n\n") if g.strip()]
        templates[name] = [line.strip() for line in grids[0]]
        mundanes[name] = [line.strip() for line in grids[1]]
    return templates, mundanes


def find_doors(grid: list[str]) -> dict[str, tuple[int, int]]:
    n = len(grid)
    doors = {}
    for i in range(n):
        if grid[0][i] == ".":
            doors["N"] = (0, i)
        if grid[n - 1][i] == ".":
            doors["S"] = (n - 1, i)
        if grid[i][0] == ".":
            doors["W"] = (i, 0)
        if grid[i][n - 1] == ".":
            doors["E"] = (i, n - 1)
    return doors


def compute_level0(mundanes: dict[str, list[str]]) -> dict[str, dict[tuple[str, str], int]]:
    """Shortest distance inside each mundane room between every pair of its 4 doorways."""
    dp = {}
    for name, grid in mundanes.items():
        n = len(grid)
        doors = find_doors(grid)
        door_pos = {pos: d for d, pos in doors.items()}
        dist_map = {}

        for start_d, start_pos in doors.items():
            q = deque([(start_pos[0], start_pos[1], 0)])
            seen = {start_pos}
            while q:
                r, c, d = q.popleft()
                if (r, c) in door_pos:
                    dist_map[(start_d, door_pos[(r, c)])] = d
                for dr, dc in OFFSETS.values():
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == "." and (nr, nc) not in seen:
                        seen.add((nr, nc))
                        q.append((nr, nc, d + 1))

        dp[name] = dist_map
    return dp


def dijkstra_template(
    template: list[str],
    sub_dp: dict[str, dict[tuple[str, str], int]],
    start_nodes: list[tuple[int, int, str]],
) -> dict[tuple[int, int, str], int]:
    """Run Dijkstra on the portal graph of a template room. Nodes are (r, c, door_dir)."""
    n = len(template)
    dist = {node: 0 for node in start_nodes}
    pq = [(0, node) for node in start_nodes]

    while pq:
        d, (r, c, side) = heapq.heappop(pq)
        if d > dist.get((r, c, side), INF):
            continue

        room_type = template[r][c]
        sub_costs = sub_dp[room_type]

        # 1. Cross inside the current sub-room to any other doorway
        for next_side in DIRS:
            if next_side == side:
                continue
            cost = sub_costs.get((side, next_side), INF)
            if cost < INF:
                nd = d + cost
                nxt = (r, c, next_side)
                if nd < dist.get(nxt, INF):
                    dist[nxt] = nd
                    heapq.heappush(pq, (nd, nxt))

        # 2. Step across the outer wall into the adjacent sub-room (cost = 1)
        dr, dc = OFFSETS[side]
        nr, nc = r + dr, c + dc
        if 0 <= nr < n and 0 <= nc < n:
            nd = d + 1
            nxt = (nr, nc, OPP[side])
            if nd < dist.get(nxt, INF):
                dist[nxt] = nd
                heapq.heappush(pq, (nd, nxt))

    return dist


def solve(data: str, expansions: int = 8, start_room: str = "T") -> int:
    templates, mundanes = parse_schematic(data)
    dp = compute_level0(mundanes)

    # First, build up `expansions` levels of recursive room summaries.
    # For the final level (`expansions`), we only need multi-source W -> any E on start_room.
    for _ in range(expansions):
        new_dp = {}
        for name, template in templates.items():
            n = len(template)
            mid = n // 2
            outer = {
                "N": (0, mid, "N"),
                "S": (n - 1, mid, "S"),
                "W": (mid, 0, "W"),
                "E": (mid, n - 1, "E"),
            }
            dist_map = {}
            for start_d, start_node in outer.items():
                dists = dijkstra_template(template, dp, [start_node])
                for end_d, end_node in outer.items():
                    dist_map[(start_d, end_d)] = dists.get(end_node, INF)
            new_dp[name] = dist_map
        dp = new_dp

    # Final query on room T: any W doorway on left column -> any E doorway on right column
    t_template = templates[start_room]
    n = len(t_template)
    starts = [(r, 0, "W") for r in range(n)]
    dists = dijkstra_template(t_template, dp, starts)
    return min(dists.get((r, n - 1, "E"), INF) for r in range(n))


if __name__ == "__main__":
    data = get_data(day=12, year=2026)
    print(solve(data))