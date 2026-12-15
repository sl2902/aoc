# https://adventofcode.com/2026/day/8
from aocd import get_data

def word_pass(data: str) -> str:
    criteria = {
                row.split(": ")[0].strip(): row.split(": ")[1] 
                for row in data.strip().splitlines()
            }
    criteria["Password start"] = int(criteria["Password start"])
    criteria["Password length"] = int(criteria["Password length"])

    base = criteria["Seed"]
    idx, step = 0, 1

    while True:
        base += base[idx: idx + step][::-1]

        if len(base) > criteria["Password start"] + criteria["Password length"]:
            break
        idx += 1
        step += 1

    return base[criteria["Password start"] - 1: criteria["Password start"] + criteria["Password length"] - 1]

if __name__ == "__main__":
    data = get_data(day=8, year=2026)
    # data = """Seed: abcde
    #         Password start: 60
    #         Password length: 8"""
    print(word_pass(data))