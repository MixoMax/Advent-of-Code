from aoc import get_data
data_lines, data_str = get_data(day_num=5, year_num=2026)
from tqdm import tqdm
from math import floor

value = 0

def append(button_value):
    global value
    if value == 0:
        value = button_value
    else:
        value = int(str(value) + str(button_value))

def multiplay(button_value):
    global value
    value = value * button_value

def divide(button_value):
    global value
    value = floor(value / button_value)

def replace(button_a, button_b):
    global value
    value_str = str(value)
    value_str = value_str.replace(str(button_a), str(button_b))
    value = int(value_str)

def octal():
    global value
    value = int(format(value, "o"))

def remove():
    global value
    value_str = str(value)
    # remove last digit
    value_str = value_str[:-1]
    value = int(value_str) if value_str else 0

def reset_value():
    global value
    value = 0

buttons = list(map(lambda x: x.replace("[", "").replace("]", ""), data_str.split(" ")))
button_funcs: list[tuple[callable, tuple]] = [(lambda: None, ())]
for button in buttons:
    if button == "bksp":
        button_funcs.append((remove, ()))
    elif button == "oct":
        button_funcs.append((octal, ()))
    elif button.startswith("*"):
        button_funcs.append((multiplay, (int(button[1:]),)))
    elif button.startswith("/"):
        button_funcs.append((divide, (int(button[1:]),)))
    elif "->" in button:
        a, b = button.split("->")
        button_funcs.append((replace, (int(a), int(b))))
    else:
        button_funcs.append((append, (int(button),)))

# Now we have a list of button functions and their arguments.
# we need to find each unique number that we can reach after pressing just three buttons
values_reached = set()
for i in tqdm(range(len(button_funcs))):
    for j in range(len(button_funcs)):
        for k in range(len(button_funcs)):    
            reset_value()
            for idx in [i, j, k]:
                button_funcs[idx][0](*button_funcs[idx][1])
            values_reached.add(value)

print(sum(values_reached))

# wrapper for button functions for part 2
def part2_call_bf(button_func):
    global value
    before_value = value
    button_func[0](*button_func[1])
    if value > 9999:
        value = before_value

def set_value(new_value):
    global value
    value = new_value


# BFS to find all unique values reachable with any number of button presses
values_reached = set([0])
while True:
    n_values_before_loop = len(values_reached)
    for _value in list(values_reached):
        for button_func in button_funcs:
            set_value(_value)
            part2_call_bf(button_func)
            values_reached.add(value)
    if len(values_reached) == n_values_before_loop:
        break

print(sum(values_reached))
