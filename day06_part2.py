#!/usr/bin/env python3

import sys
import re
import math

if len(sys.argv) != 2:
    print("Help: {} <filename>".format(sys.argv[0]))
    sys.exit(0)

POSITIONS = {
    1: (47,30),
    2: (29,59),
    3: (56,35)
}
FIND_ID = 2026

def find_by_id(grid, id):
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == id:
                return (x, y)

ids = {}
with open(sys.argv[1]) as file:
    for line in file:
        match = re.fullmatch(r"(\d+)-(.+)", line.strip())
        initial_id = int(match.group(1))
        for val in [int(x) for x in match.group(2).split(",")]:
            if val not in ids:
                ids[val] = [initial_id]
            else:
                ids[val].append(initial_id)
            if initial_id not in ids:
                ids[initial_id] = [val]
            else:
                ids[initial_id].append(val)

# there are four corners, each with two potential starting orientations - try each until we find the one with the ids in the right positions
for corner_id, corner_connections in ids.items():
    if len(corner_connections) == 2: # is a corner
        for second_id in corner_connections:
            grid_dim = int(math.sqrt(len(ids)))
            grid = [[] for x in range(grid_dim)]
            added = {corner_id, second_id}
            grid[0].append(corner_id)
            grid[0].append(second_id)

            for y in range(grid_dim):
                for x in range(grid_dim):
                    connected_to = []
                    if x > 0:
                        connected_to.append(grid[y][x-1])
                    if y > 0:
                        connected_to.append(grid[y-1][x])

                    if y==0 and (x==0 or x==1):
                        continue

                    for id, connections in ids.items():
                        if id in added:
                            continue
                        if len(connected_to) == 1 and len(connections) > 3:
                            continue # this is not an edge or corner
                        
                        if all(conn in connections for conn in connected_to):
                            grid[y].append(id)
                            added.add(id)
                            break

            # check this orientation against the known positions
            match = True
            coords_of_1 = find_by_id(grid, 1)
            #print("Coordinates of 1 in grid: {}".format(coords_of_1))
            coordinate_offset = (coords_of_1[0] - POSITIONS[1][0], coords_of_1[1] - POSITIONS[1][1])
            #print("Coordinate offset: {}".format(coordinate_offset))
            for pos_id, (pos_x, pos_y) in POSITIONS.items():
                #print("Check at position ({}, {}):".format(pos_y+coordinate_offset[1], pos_x+coordinate_offset[0]))
                check_x = pos_x + coordinate_offset[0]
                check_y = pos_y + coordinate_offset[1]
                if check_x < 0 or check_x >= grid_dim or check_y < 0 or check_y >= grid_dim:
                    match = False
                elif grid[check_y][check_x] != pos_id:
                    match = False
            if match:
                coords_of_2026 = find_by_id(grid, 2026)
                print("Coordinates of 2026 in grid: {},{}".format(coords_of_2026[0]-coordinate_offset[0], coords_of_2026[1]-coordinate_offset[1]))
