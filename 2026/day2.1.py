# https://adventofcode.com/2026/day/2

waytracker = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4, 
    'v': 5,
}

# these two functions assume that data which is a repeated roygbv string
# is passed in
# def track_position(data, p, position):
#     for i, loc in enumerate(data):
#         if i == 0 and loc == p:
#             return 6
#         if loc == p:
#             return i
#     return 0

# def fulminating_farmland(data, prog):
#     distance, cur_pos = 0, 0
#     for p in prog:
#         cur_pos = track_position(data, p, cur_pos)
#         print(p, cur_pos)
#         distance += cur_pos
#         data = data[cur_pos:]

#     return distance

def fulminating_farmland(prog):
    distance, cur_pos = 0, 0
    for p in prog:
        next_pos = waytracker.get(p, 0)
        distance += (next_pos - cur_pos - 1) % 6 + 1
        cur_pos = next_pos

    return distance

    

from aocd import get_data

if __name__ == "__main__":

    prog = get_data(day=2, year=2026)
    # prog = 'obbvb'

    print(fulminating_farmland(prog))