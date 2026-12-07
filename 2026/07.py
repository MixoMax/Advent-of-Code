from aoc import get_data
data_lines, data_str = get_data(day_num=7, year_num=2026)
from tqdm import tqdm

coordinates = {}
num_coordinates = 0
while True:
    for line in data_lines:
        parts = line.split(" ")
        name = parts[0]
        if "is at" in line:
            coords = parts[-1].split(",")
            x, y = int(coords[0]), int(coords[1])
            coordinates[name] = (x, y)
        elif "is between" in line:
            middle_name = name
            left_name = parts[3]
            right_name = parts[5]
            if left_name in coordinates and right_name in coordinates:
                x1, y1 = coordinates[left_name]
                x2, y2 = coordinates[right_name]
                x = (x1 + x2) // 2
                y = (y1 + y2) // 2
                coordinates[middle_name] = (x, y)
            elif left_name in coordinates and middle_name in coordinates:
                x1, y1 = coordinates[left_name]
                xm, ym = coordinates[middle_name]
                x2 = 2 * xm - x1
                y2 = 2 * ym - y1
                coordinates[right_name] = (x2, y2)
            elif right_name in coordinates and middle_name in coordinates:
                x2, y2 = coordinates[right_name]
                xm, ym = coordinates[middle_name]
                x1 = 2 * xm - x2
                y1 = 2 * ym - y2
                coordinates[left_name] = (x1, y1)
        elif "from" in line:
            other_name = parts[-1]
            offset = parts[2].split(",")
            dx, dy = int(offset[0]), int(offset[1])
            if other_name in coordinates:
                x, y = coordinates[other_name]
                coordinates[name] = (x + dx, y + dy)
            elif name in coordinates:
                x, y = coordinates[name]
                coordinates[other_name] = (x - dx, y - dy)
    if len(coordinates) == num_coordinates:
        break
    num_coordinates = len(coordinates)

print(coordinates.get("SHOVEL"))

from fractions import Fraction

equations = {}

def eliminate(row, known, name):
    factor = row.get(name, 0)
    if factor:
        for key, value in known.items():
            row[key] = row.get(key, 0) - factor * value
            if row[key] == 0:
                del row[key]

for line in data_lines:
    parts = line.split()
    if not parts:
        continue
    name = parts[0]

    if parts[2] == "at":
        # A = (x, y)
        x, y = map(int, parts[3].split(","))
        terms = [(name, 1)]
    elif parts[2] == "between":
        # 2*M - A - B = (0, 0)
        x, y = 0, 0
        terms = [(name, 2), (parts[3], -1), (parts[5], -1)]
    else:
        # A - B = (dx, dy)
        x, y = map(int, parts[2].split(","))
        terms = [(name, 1), (parts[4], -1)]

    row = {"rhs_x": x, "rhs_y": y}
    for location, coefficient in terms:
        row[location] = row.get(location, 0) + coefficient

    for pivot, known in equations.items():
        eliminate(row, known, pivot)

    pivot = next((k for k in row if k.isupper() and row[k]), None)
    if pivot is None:
        if row.get("rhs_x", 0) or row.get("rhs_y", 0):
            exit()
        continue

    scale = row[pivot]
    row = {k: Fraction(v) / scale for k, v in row.items() if v}
    for known in equations.values():
        eliminate(known, row, pivot)
    equations[pivot] = row

coordinates = {}
for name, row in equations.items():
    if sum(k.isupper() for k in row) == 1:
        coordinates[name] = (row.get("rhs_x", 0), row.get("rhs_y", 0))

print(*coordinates["X"], sep=",")