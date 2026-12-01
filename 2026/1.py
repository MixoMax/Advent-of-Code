from aoc import get_data
data_lines, data_str = get_data(day_num=1, year_num=2026)

from collections import Counter
from math import prod

counts = Counter(map(int, data_str.split()))
result = prod(item_id for item_id, _ in counts.most_common(3))
print(result)

result_2 = prod(item_id for item_id, _ in counts.most_common()[-3:])
print(result_2)