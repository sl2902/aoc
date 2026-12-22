# https://adventofcode.com/2026/day/11
from aocd import get_data

from dataclasses import dataclass


INF = 10**30  # larger than any threshold or shifted value in this input


@dataclass(frozen=True)
class Inst:
    op: str            # "+" or "-"
    operand: int
    op_pos: str        # "l" for `c - acc`, "r" for `acc + c` / `acc - c`
    cond_sign: str | None
    cond_val: int | None


def parse_instructions(lines: list[str]) -> list[Inst]:
    insts = []
    for raw in lines:
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        left, op, right = parts[2], parts[3], parts[4]
        if op == "-":
            if left == "acc":
                op_pos, operand = "r", int(right)
            else:
                op_pos, operand = "l", int(left)
        else:
            op_pos = "r"
            operand = int(right if left == "acc" else left)

        cond_sign = cond_val = None
        if "if" in parts:
            idx = parts.index("if")
            cond_sign = parts[idx + 2]
            cond_val = int(parts[idx + 3])

        insts.append(Inst(op, operand, op_pos, cond_sign, cond_val))
    return insts


def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Sort and merge overlapping or adjacent closed intervals [lo, hi]."""
    if not intervals:
        return []
    intervals.sort()
    merged = [intervals[0]]
    for lo, hi in intervals[1:]:
        prev_lo, prev_hi = merged[-1]
        if lo <= prev_hi + 1:
            merged[-1] = (prev_lo, max(prev_hi, hi))
        else:
            merged.append((lo, hi))
    return merged


def intersect(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int] | None:
    lo = max(a[0], b[0])
    hi = min(a[1], b[1])
    return (lo, hi) if lo <= hi else None


def invert_interval(inst: Inst, iv: tuple[int, int]) -> tuple[int, int]:
    """Exact preimage of closed interval [lo, hi] under `+` or `-`."""
    lo, hi = iv
    if inst.op == "+":
        return (lo - inst.operand, hi - inst.operand)
    if inst.op_pos == "l":  # y = c - x  <=>  x = c - y (reverses endpoints)
        return (inst.operand - hi, inst.operand - lo)
    return (lo + inst.operand, hi + inst.operand)


def count_matching_inputs(lines: list[str], target: int = 2026) -> int:
    insts = parse_instructions(lines)
    # Start from the single closed interval [2026, 2026]
    targets: list[tuple[int, int]] = [(target, target)]

    for inst in reversed(insts):
        nxt: list[tuple[int, int]] = []

        if inst.cond_sign is None:
            for iv in targets:
                nxt.append(invert_interval(inst, iv))
        else:
            if inst.cond_sign == "<":
                true_dom = (-INF, inst.cond_val - 1)
                false_dom = (inst.cond_val, INF)
            else:  # ">"
                true_dom = (inst.cond_val + 1, INF)
                false_dom = (-INF, inst.cond_val)

            for iv in targets:
                # Branch 1: condition was True, so x in true_dom and f(x) in iv
                pre = invert_interval(inst, iv)
                hit_true = intersect(pre, true_dom)
                if hit_true is not None:
                    nxt.append(hit_true)

                # Branch 2: condition was False, so acc stayed x in iv ∩ false_dom
                hit_false = intersect(iv, false_dom)
                if hit_false is not None:
                    nxt.append(hit_false)

        targets = merge_intervals(nxt)

    return sum(hi - lo + 1 for lo, hi in targets)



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
    print(count_matching_inputs(data))