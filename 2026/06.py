from aoc import get_data
data_lines, data_str = get_data(day_num=6, year_num=2026)
from tqdm import tqdm

connections = {}
for line in data_lines:
    light_start, other = line.split("-")
    other_lights = list(map(int, other.split(",")))
    light_start = int(light_start)

    if light_start not in connections:
        connections[light_start] = set(other_lights)
    else:
        connections[light_start].update(set(other_lights))
    
    for light in other_lights:
        if light not in connections:
            connections[light] = set([light_start])
        else:
            connections[light].add(light_start)
        

four_corners = []
for light, connected in connections.items():
    if len(connected) == 2:
        four_corners.append(light)

# now find the one light farthest from the four corners (ie in the center) using man distance
distances = {light: 0 for light in four_corners} # light -> distance
while len(distances) < len(connections):
    new_distances = {}
    for light, distance in distances.items():
        for connected_light in connections[light]:
            if connected_light not in distances:
                new_distances[connected_light] = distance + 1
    distances.update(new_distances)

max_distance = max(distances.values())
for light, distance in distances.items():
    if distance == max_distance:
        print(light)

# part one done!

coordinate_map = {
    (47,30): 1,
    (29, 59): 2,
    (56, 35): 3
}
# these lights are at these coordinates as per the puzzle rules.
# all lights are on a grid, so each light is connected to its 4 neighbors (up, down, left, right) if they exist (so 3 only when on edge and 2 only when in a corner)
# we now need to build the whole grid from these three starting coordinates
# to do this, we can use the four corners of the grid and build it from the outside in
from collections import deque


def distances_from(start):
    dist = {start: 0}
    queue = deque([start])

    while queue:
        light = queue.popleft()
        for neighbor in connections[light]:
            if neighbor not in dist:
                dist[neighbor] = dist[light] + 1
                queue.append(neighbor)

    return dist


def build_grid(anchors):
    corner_dist = {c: distances_from(c) for c in four_corners}
    (anchor_x, anchor_y), anchor_id = next(iter(anchors.items()))

    for origin in four_corners:
        d0 = corner_dist[origin]
        side = min(d0[c] for c in four_corners if c != origin)

        for right in four_corners:
            if d0[right] != side:
                continue  # Only corners sharing an edge with origin qualify.

            dr = corner_dist[right]

            def local_position(light):
                x = (d0[light] - dr[light] + side) // 2
                return x, d0[light] - x

            local_x, local_y = local_position(anchor_id)
            offset_x = anchor_x - local_x
            offset_y = anchor_y - local_y

            def position(light):
                x, y = local_position(light)
                return x + offset_x, y + offset_y

            if all(position(light) == xy for xy, light in anchors.items()):
                return {position(light): light for light in connections}


coordinate_map = build_grid(coordinate_map)
x, y = next(xy for xy, light in coordinate_map.items() if light == 2026)
print(f"{x},{y}")