# https://adventofcode.com/2026/day/1
"""
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""
from collections import Counter
from functools import reduce
from aocd import get_data

def fulminating_farmland(inp: list[int]) -> int:
    counter = Counter(inp)
    return reduce(lambda acc, b: acc * b[0], list(counter.most_common())[-3:], 1)

if __name__ == "__main__":
    # ids = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
    ids = get_data(day=1, year=2026)  # This line fetches the input data from the Advent of Code website, but it's not used in this example.
    new_ids = [int(id) for id in ids.split("\n")]
    print(fulminating_farmland(new_ids))

