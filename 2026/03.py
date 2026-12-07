from aoc import get_data
square_positions = set([(x, y) for y, line in enumerate(get_data(day_num=3, year_num=2026)[0]) for x, char in enumerate(line) if char == "#"])
print(
    sum([1 for x, y in square_positions for right_x, top_y in square_positions if top_y == y and right_x > x and (x, y + (right_x - x)) in square_positions and (right_x, y + (right_x - x)) in square_positions]),
    sum([1 for pos1 in square_positions for pos2 in square_positions if pos2 != pos1 and (pos1[0] - (pos2[1] - pos1[1]), pos1[1] + (pos2[0] - pos1[0])) in square_positions and (pos2[0] - (pos2[1] - pos1[1]), pos2[1] + (pos2[0] - pos1[0])) in square_positions]) // 4,
sep="\n")
