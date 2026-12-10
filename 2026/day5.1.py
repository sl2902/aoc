# https://adventofcode.com/2026/day/5
from aocd import get_data
from itertools import product

def parse_buttons(val: int, button: str) -> set[int]:
    if button == "[oct]":
        return int(oct(val)[2:])
    if button == "[bksp]":
        return 0 if val < 10 else int(str(val)[:-1])
    inner = button[1: -1]
    if "->" in inner:
        start, end = inner.split("->")
        return int(str(val).replace(start, end))
    if inner.startswith("*"):
        return val * int(inner[1:])
    if inner.startswith("/"):
        return val // int(inner[1:])
    return int(f"{str(val)}{inner}")

def rhythmic_factory(data: str, max_presses: int = 3) -> int:
    options = data.strip().split()
    print(f"Options: {options}")
    final_values = set({0})
    for press in range(1, max_presses + 1):
        for combo in product(options, repeat=press):
            val = 0
            for button in combo:
                val = parse_buttons(val, button)
                final_values.add(val)

    return sum(final_values)

if __name__ == "__main__":
    data = get_data(day=5, year=2026)
    # data = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    print(rhythmic_factory(data))