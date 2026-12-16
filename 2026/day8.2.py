# https://adventofcode.com/2026/day/8
from aocd import get_data
import math

def char_at(seed: str, pos: int) -> str:
    n0 = len(seed)
    while pos >= n0:
        offset = pos - n0
        # Find chunk k (1-indexed) where k*(k-1)//2 <= offset < k*(k+1)//2
        k = (math.isqrt(8 * offset + 1) + 1) // 2
        start_k = n0 + k * (k - 1) // 2
        d = pos - start_k
        pos = 2 * k - 2 - d
    return seed[pos]


def word_pass(data: str, start_pos: int = 100_000_000_000_000) -> str:
    criteria = {
        row.split(": ")[0].strip(): row.split(": ")[1]
        for row in data.strip().splitlines()
    }
    start = int(criteria["Password start"]) + start_pos
    length = int(criteria["Password length"])
    seed = criteria["Seed"]

    return "".join(char_at(seed, p) for p in range(start - 1, start - 1 + length))

if __name__ == "__main__":
    data = get_data(day=8, year=2026)
    # data = """Seed: abcde
    #         Password start: 60
    #         Password length: 8"""
    print(word_pass(data))