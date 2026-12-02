from aoc import get_data
data_lines, data_str = get_data(day_num=2, year_num=2026)

from collections import Counter

colors = "roygbv"
current = colors.index("r")
distance = 0

for instruction in data_str:
    target = colors.index(instruction)
    step = (target - current) % len(colors)
    distance += step or len(colors)
    current = target

print(distance)

from collections import Counter

counts = Counter(data_str)
colors = "roygbv"
current = colors.index("r")
distance = 0

for color in "rvbgyo":
    copies = counts[color]
    if copies == 0:
        continue

    target = colors.index(color)
    first_step = (target - current) % 6 or 6
    distance += first_step + 6 * (copies - 1)
    current = target

print(distance)