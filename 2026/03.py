from aoc import get_data
from tqdm import tqdm
data_lines, data_str = get_data(day_num=3, year_num=2026)

square_positions = []

for y, line in enumerate(data_lines):
    for x, char in enumerate(line):
        if char == "#":
            square_positions.append((x, y))

square_positions_set = set(square_positions)

grid_aligned_rects = []

for pos1 in tqdm(square_positions):
    x, y = pos1
    # find three other positions such that:
    # pos1.x == pos2.x and pos1.y == pos3.y and pos2.y == pos4.y and pos3.x == pos4.x
    for pos2 in square_positions:
        if pos2[0] == x and pos2[1] != y:
            for pos3 in square_positions:
                if pos3[1] == y and abs(pos3[0] - x) == abs(pos2[1] - y):
                    for pos4 in square_positions:
                        if pos4[0] == pos3[0] and pos4[1] == pos2[1]:
                            grid_aligned_rects.append((pos1, pos2, pos3, pos4))

print(len(grid_aligned_rects) // 4)

# Part 2
rects = []
for pos1 in tqdm(square_positions):
    for pos2 in square_positions:
        if pos2 == pos1:
            continue
        dx = pos2[0] - pos1[0]
        dy = pos2[1] - pos1[1]
        pos3_1 = (pos1[0] - dy, pos1[1] + dx)
        pos3_2 = (pos1[0] + dy, pos1[1] - dx)
        for pos3 in [pos3_1, pos3_2]:
            pos4 = (pos3[0] + dx, pos3[1] + dy)
            if pos3 in square_positions_set and pos4 in square_positions_set:
                rects.append((pos1, pos2, pos3, pos4))

print(len(rects) // 8)
