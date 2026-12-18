# https://adventofcode.com/2026/day/9
from aocd import get_data

DIRS = {
    "|": {"N", "S"},
    "-": {"E", "W"},
    "F": {"S", "E"},
    "7": {"S", "W"},
    "L": {"N", "E"},
    "J": {"N", "W"},
}

BASE_TIME = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

OFFSETS = {
    "N": (-1, 0, "S"),
    "S": (1, 0, "N"),
    "W": (0, -1, "E"),
    "E": (0, 1, "W"),
}


def get_candidates(grid: list[list[str]], r: int, c: int) -> list[str]:
    rows, cols = len(grid), len(grid[0])
    must = set()
    cannot = set()
    for d, (dr, dc, opp) in OFFSETS.items():
        nr, nc = r + dr, c + dc
        if not (0 <= nr < rows and 0 <= nc < cols) or grid[nr][nc] == "#":
            cannot.add(d)
        elif grid[nr][nc] in DIRS:
            if opp in DIRS[grid[nr][nc]]:
                must.add(d)
            else:
                cannot.add(d)
    return [
        ch for ch, conns in DIRS.items()
        if must <= conns and not (cannot & conns)
    ]


def has_premature_loop(grid: list[list[str]], start_r: int, start_c: int, total_trace_cells: int) -> bool:
    """Trace the path containing (start_r, start_c). Return True if it closes a loop smaller than total_trace_cells."""
    rows, cols = len(grid), len(grid[0])
    visited = {(start_r, start_c)}
    stack = [(start_r, start_c)]
    closed = True

    while stack:
        r, c = stack.pop()
        ch = grid[r][c]
        if ch not in DIRS:
            closed = False
            continue
        for d in DIRS[ch]:
            dr, dc, _ = OFFSETS[d]
            nr, nc = r + dr, c + dc
            if not (0 <= nr < rows and 0 <= nc < cols) or grid[nr][nc] == "#":
                return True  # illegal wall hit
            if grid[nr][nc] == ".":
                closed = False
            elif (nr, nc) not in visited:
                visited.add((nr, nc))
                stack.append((nr, nc))

    return closed and len(visited) < total_trace_cells


def propagate(grid: list[list[str]], total_trace_cells: int) -> bool:
    """Deduce forced cells in place. Return False if a contradiction or illegal mini-loop occurs."""
    rows, cols = len(grid), len(grid[0])
    changed = True
    while changed:
        changed = False
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != ".":
                    continue
                cands = get_candidates(grid, r, c)
                if not cands:
                    return False
                if len(cands) == 1:
                    grid[r][c] = cands[0]
                    if has_premature_loop(grid, r, c, total_trace_cells):
                        return False
                    changed = True
    return True


def backtrack(grid: list[list[str]], total_trace_cells: int) -> list[list[str]] | None:
    if not propagate(grid, total_trace_cells):
        return None

    rows, cols = len(grid), len(grid[0])
    best_cell = None
    best_cands = None

    # MRV: pick the undecided '.' cell with the fewest remaining options
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == ".":
                cands = get_candidates(grid, r, c)
                if not cands:
                    return None
                if best_cands is None or len(cands) < len(best_cands):
                    best_cell = (r, c)
                    best_cands = cands
                    if len(best_cands) == 2:
                        break
        if best_cands is not None and len(best_cands) == 2:
            break

    # No '.' cells left -> full valid single loop!
    if best_cell is None:
        return grid

    r, c = best_cell
    for ch in best_cands:
        nxt = [row[:] for row in grid]
        nxt[r][c] = ch
        if has_premature_loop(nxt, r, c, total_trace_cells):
            continue
        solved = backtrack(nxt, total_trace_cells)
        if solved is not None:
            return solved

    return None


def solve_single_loop(data: str) -> int:
    grid = [list(line.strip()) for line in data.strip().splitlines() if line.strip()]
    total_trace_cells = sum(1 for row in grid for ch in row if ch != "#")

    solved = backtrack(grid, total_trace_cells)
    if solved is None:
        raise ValueError("No valid single-loop solution found")

    total = 0
    for r, row in enumerate(solved):
        for c, ch in enumerate(row):
            if ch in BASE_TIME:
                total += BASE_TIME[ch] * (1 + r + 1000 * c)
    return total

if __name__ == "__main__":
    data = get_data(day=9, year=2026)
    # data = """Seed: abcde
    #         Password start: 60
    #         Password length: 8"""
    print(solve_single_loop(data))