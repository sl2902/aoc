# https://adventofcode.com/2026/day/12
from aocd import get_data

def update_acc(op, operand, op_pos, acc):
    if op == "+":
        return acc + operand
    elif op == "-" and op_pos == "l":
        return operand - acc
    elif op == "-" and op_pos == "r":
        return acc - operand
    elif op == "*":
        return acc * operand
    elif op == "/":
        return acc // operand

    return acc

def sprawling_warehouse(data: list[str], acc: int = 2026) -> int:
    for i, line in enumerate(data):
        parts = line.split()
        if parts[0] == "#": continue
        op = parts[3]
        operand = int(parts[2]) if parts[4].startswith("acc") else int(parts[4])
        op_pos = "l" if op == "-" and parts[4].startswith("acc") else "r"
        if 'if' in line:
            sign = parts[-2]
            if sign == "<":
                if acc < int(parts[-1]):
                    acc = update_acc(op, operand, op_pos, acc)
            else:
                if acc > int(parts[-1]):
                    acc = update_acc(op, operand, op_pos, acc)
        else:
            acc = update_acc(op, operand, op_pos, acc)
        print(f"iteration {i+1} value of acc {acc}")

    return acc

if __name__ == "__main__":
    data = get_data(day=11, year=2026)
    # data = """acc = acc + 48 if acc < 460
    #     acc = 1538 - acc
    #     acc = 2109 - acc if acc > 1055
    #     acc = acc + 513
    #     acc = acc + -8 if acc > 1554
    #     acc = 3937 - acc
    #     acc = 4773 - acc if acc > 2385
    #     acc = acc + 1 if acc > 2380
    #     acc = 4765 - acc if acc < 2382
    #     acc = acc + -1 if acc < 2384
    #     acc = 4769 - acc if acc < 2385
    #     acc = acc + -359
    #     """
    data = data.strip().splitlines()
    print(sprawling_warehouse(data))
