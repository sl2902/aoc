# https://adventofcode.com/2026/day/4
from aocd import get_data

def min_period(barcode: str) -> int:
    n = len(barcode)
    for p in range(1, n + 1):
        valid = True
        for offset in range(p):
            seen = None
            for i in range(offset, n, p):
                ch = barcode[i]
                if ch != "?":
                    if seen is None:
                        seen = ch
                    if seen != ch:
                        valid = False
                        break

            if not valid:
                break
        if valid:
            return p
    return n


def perilous_pier(data: list[str]) -> int:
    return sum(min_period(barcode.strip()) for barcode in data.splitlines() if barcode.strip())


if __name__ == "__main__":
    data = get_data(day=4, year=2026)
    # data = "rgbrgbrgbr"
    print(perilous_pier(data))