# https://adventofcode.com/2026/day/7
from aocd import get_data
import re


def parse_rules(lines: list[str]) -> dict[str, tuple]:
    rules = {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
            name, x, y = m.groups()
            rules[name] = ("at", int(x), int(y))
        elif m := re.fullmatch(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", line):
            name, dx, dy, ref = m.groups()
            rules[name] = ("from", int(dx), int(dy), ref)
        elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
            name, a, b = m.groups()
            rules[name] = ("between", a, b)
    return rules


def find_shovel(lines: list[str], target: str = "SHOVEL") -> tuple[int, int]:
    rules = parse_rules(lines)
    known: dict[str, tuple[int, int]] = {}

    def resolve(name: str) -> tuple[int, int]:
        if name in known:
            return known[name]

        rule = rules[name]
        if rule[0] == "at":
            _, x, y = rule
            pos = (x, y)
        elif rule[0] == "from":
            _, dx, dy, ref = rule
            rx, ry = resolve(ref)
            pos = (rx + dx, ry + dy)
        elif rule[0] == "between":
            _, a, b = rule
            ax, ay = resolve(a)
            bx, by = resolve(b)
            pos = ((ax + bx) // 2, (ay + by) // 2)

        known[name] = pos
        return pos

    return resolve(target)

if __name__ == "__main__":
    data = get_data(day=7, year=2026)
    # data = """A is at 10606,13707
    #             B is +17,-161 from A
    #             C is -91,+60 from D
    #             E is at 10379,13888
    #             G is +0,-0 from H
    #             SHOVEL is between F and C
    #             F is at 9960,13817
    #             D is between E and B"""
    lines = data.strip().splitlines()
    print(find_shovel(lines))