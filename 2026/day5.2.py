# https://adventofcode.com/2026/day/5
from aocd import get_data
from collections import deque

def parse_buttons(val: int, button: str) -> set[int]:
    if button == "[oct]":
        next_button = int(oct(val)[2:])
    elif button == "[bksp]":
        next_button = 0 if val < 10 else int(str(val)[:-1])
    else:
        inner = button[1: -1]
        if "->" in inner:
            start, end = inner.split("->")
            next_button = int(str(val).replace(start, end))
        elif inner.startswith("*"):
            next_button = val * int(inner[1:])
        elif inner.startswith("/"):
            next_button = val // int(inner[1:])
        else:
            next_button = int(f"{str(val)}{inner}")
    return val if next_button > 9999 else next_button

def rhythmic_factory(data: str) -> int:
    options = data.strip().split()
    visited = {0}
    queue = deque([0])

    while queue:
        current_value = queue.popleft()
        for button in options:
            next_value = parse_buttons(current_value, button)
            if next_value not in visited:
                visited.add(next_value)
                queue.append(next_value)

    return sum(visited)

if __name__ == "__main__":
    data = get_data(day=5, year=2026)
    # data = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    print(rhythmic_factory(data))