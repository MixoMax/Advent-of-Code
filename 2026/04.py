from aoc import get_data
data_lines, data_str = get_data(day_num=4, year_num=2026)

from tqdm import tqdm

def is_substr(longer, shorter):
    try:
        for idx, char in enumerate(shorter):
            if char != "?":
                if longer[idx] != char:
                    return False
    except IndexError:
        return False
    return True

def divisors(num):
    divs = []
    for i in range(1, num + 1):
        if num % i == 0:
            divs.append(i)
    return divs

n_instructions = 0
for line in data_lines:
    n_chars_not_q = sum(1 for c in line if c != "?")
    if n_chars_not_q == 1:
        n_instructions += 1
    elif n_chars_not_q == 2:
        n_instructions += len(set(line))
    else:
        for rep_size in divisors(len(line)):
            pattern = line[:rep_size]
            n_repeats = len(line) // rep_size
            for i in range(n_repeats):
                if not is_substr(line[i * rep_size:(i + 1) * rep_size], pattern):
                    break
            else:
                n_instructions += len(pattern)

def min_instructions(line):
    known = [(i, color) for i, color in enumerate(line) if color != "?"]

    _iter = tqdm(range(1, len(line) + 1)) if len(line) > 100 else range(1, len(line) + 1)
    for k in _iter:
        slots = {}
        for i, color in known:
            slot = i % k
            if slot in slots and slots[slot] != color:
                break
            slots[slot] = color
        else:
            return k

print(sum(min_instructions(line) for line in data_lines if line))

print(min_instructions(data_str.replace("\n", "")))