# https://adventofcode.com/2026/day/6
from aocd import get_data
from collections import defaultdict
import math


def parse_graph(lines: list[str]) -> dict[int, set[int]]:
    adj: dict[int, set[int]] = defaultdict(set)
    for line in lines:
        line = line.strip()
        if not line:
            continue
        left, right = line.split("-")
        u = int(left)
        for v_str in right.split(","):
            v = int(v_str)
            adj[u].add(v)
            adj[v].add(u)
    return adj


def obscured_airfield(lines: list[str]) -> int:
    adj = parse_graph(lines)
    while len(adj) > 1:
        # Outer ring consists of corners (deg 2) and border edges (deg 3)
        border = [node for node, nbrs in adj.items() if len(nbrs) <= 3]
        for node in border:
            for nbr in adj[node]:
                adj[nbr].discard(node)
            del adj[node]
    return next(iter(adj))


if __name__ == "__main__":
    data = get_data(day=6, year=2026)
    # data = """7-8
    #         6-9,8
    #         1-4,6
    #         5-7,6,2
    #         9-2,4
    #         3-1
    #         8-3"""
    lines = data.strip().splitlines()
    print(obscured_airfield(lines))