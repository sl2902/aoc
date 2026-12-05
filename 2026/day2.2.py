# https://adventofcode.com/2026/day/2

waytracker = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4, 
    'v': 5,
}

def step_distance(curr_color: str, next_color: str) -> int:
    curr_pos = waytracker.get(curr_color, 0)
    next_pos = waytracker.get(next_color, 0)
    return (next_pos - curr_pos - 1) % 6 + 1

def fulminating_farmland(prog):
    counts = Counter(prog)
    curr_color = "r"
    distance = 0

    for _ in range(len(prog)):
        best_color = max(
            (c for c, cnt in counts.items() if cnt > 0),
            key=lambda c: step_distance(curr_color, c)
        )
        distance += step_distance(curr_color, best_color)
        curr_color = best_color
        counts[best_color] -= 1
    return distance
    

from aocd import get_data
from collections import Counter

if __name__ == "__main__":

    prog = get_data(day=2, year=2026)
    # prog = 'rybryb'

    print(fulminating_farmland(prog))