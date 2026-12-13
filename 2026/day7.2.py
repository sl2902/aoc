# https://adventofcode.com/2026/day/7
from aocd import get_data
import re
from fractions import Fraction


def solve_linear_system(
    equations: list[tuple[dict[str, int], int]],
    target: str,
) -> int:
    """Solve for `target` via exact Gaussian elimination over Rationals."""
    # Collect all variables that appear in the equations
    vars_list = sorted({v for coeffs, _ in equations for v in coeffs})
    col_of = {v: i for i, v in enumerate(vars_list)}
    n_vars = len(vars_list)

    # Build augmented matrix [A | b]
    mat = []
    for coeffs, rhs in equations:
        row = [Fraction(0)] * (n_vars + 1)
        for v, c in coeffs.items():
            row[col_of[v]] += c
        row[n_vars] = Fraction(rhs)
        mat.append(row)

    # Gaussian elimination to reduced row echelon form (RREF)
    pivot_row = 0
    pivot_cols = {}
    for col in range(n_vars):
        if pivot_row >= len(mat):
            break
        # Find a non-zero pivot in this column
        found = None
        for r in range(pivot_row, len(mat)):
            if mat[r][col] != 0:
                found = r
                break
        if found is None:
            continue

        mat[pivot_row], mat[found] = mat[found], mat[pivot_row]
        pv = mat[pivot_row][col]
        mat[pivot_row] = [val / pv for val in mat[pivot_row]]

        # Eliminate this column from all other rows
        for r in range(len(mat)):
            if r != pivot_row and mat[r][col] != 0:
                factor = mat[r][col]
                mat[r] = [
                    mat[r][c] - factor * mat[pivot_row][c]
                    for c in range(n_vars + 1)
                ]

        pivot_cols[col] = pivot_row
        pivot_row += 1

    # Read off target if its row is simply: 1 * target = value
    t_col = col_of[target]
    if t_col not in pivot_cols:
        raise ValueError(f"{target} is underdetermined (no unique value)")
    row = mat[pivot_cols[t_col]]
    if any(row[c] != 0 for c in range(n_vars) if c != t_col):
        raise ValueError(f"{target} still depends on another free variable")

    ans = row[n_vars]
    assert ans.denominator == 1, f"Non-integer result for {target}: {ans}"
    return int(ans)


def solve_all_coordinates(lines: list[str], target: str = "X") -> tuple[int, int]:
    known: dict[str, tuple[int, int]] = {}
    from_rules: list[tuple[str, int, int, str]] = []
    between_rules: list[tuple[str, str, str]] = []

    for line in lines:
        line = line.strip()
        if not line:
            continue
        if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
            name, x, y = m.groups()
            known[name] = (int(x), int(y))
        elif m := re.fullmatch(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", line):
            a, dx, dy, b = m.groups()
            from_rules.append((a, int(dx), int(dy), b))
        elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
            a, b, c = m.groups()
            between_rules.append((a, b, c))

    # First run fast forward/backward propagation to shrink the number of unknowns
    changed = True
    while changed and target not in known:
        changed = False
        for a, dx, dy, b in from_rules:
            if a not in known and b in known:
                known[a] = (known[b][0] + dx, known[b][1] + dy)
                changed = True
            elif b not in known and a in known:
                known[b] = (known[a][0] - dx, known[a][1] - dy)
                changed = True
        for a, b, c in between_rules:
            if a not in known and b in known and c in known:
                known[a] = ((known[b][0] + known[c][0]) // 2, (known[b][1] + known[c][1]) // 2)
                changed = True
            elif b not in known and a in known and c in known:
                known[b] = (2 * known[a][0] - known[c][0], 2 * known[a][1] - known[c][1])
                changed = True
            elif c not in known and a in known and b in known:
                known[c] = (2 * known[a][0] - known[b][0], 2 * known[a][1] - known[b][1])
                changed = True

    if target in known:
        return known[target]

    # Build linear equations for the remaining unknowns only
    eq_x: list[tuple[dict[str, int], int]] = []
    eq_y: list[tuple[dict[str, int], int]] = []

    def add_eq(eq_list, terms: list[tuple[str, int]], rhs: int):
        coeffs: dict[str, int] = {}
        for var, c in terms:
            if var in known:
                # Move known constant to RHS
                val = known[var][0] if eq_list is eq_x else known[var][1]
                rhs -= c * val
            else:
                coeffs[var] = coeffs.get(var, 0) + c
        if coeffs:
            eq_list.append((coeffs, rhs))

    for a, dx, dy, b in from_rules:
        add_eq(eq_x, [(a, 1), (b, -1)], dx)
        add_eq(eq_y, [(a, 1), (b, -1)], dy)

    for a, b, c in between_rules:
        add_eq(eq_x, [(a, 2), (b, -1), (c, -1)], 0)
        add_eq(eq_y, [(a, 2), (b, -1), (c, -1)], 0)

    return solve_linear_system(eq_x, target), solve_linear_system(eq_y, target)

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
    print(solve_all_coordinates(lines))