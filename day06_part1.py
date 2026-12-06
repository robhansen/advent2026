#!/usr/bin/env python3

import sys
import re
import math

if len(sys.argv) != 2:
    print("Help: {} <filename>".format(sys.argv[0]))
    sys.exit(0)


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

grid_dim = int(math.sqrt(len(ids)))
grid = [[] for x in range(grid_dim)]

added = set()
for y in range(grid_dim):
    for x in range(grid_dim):
        connected_to = []
        if x > 0:
            connected_to.append(grid[y][x-1])
        if y > 0:
            connected_to.append(grid[y-1][x])
        
        if len(connected_to) == 0: # find a starting corner
            for id, connected in ids.items():
                if len(connected) == 2: # is a corner
                    grid[y].append(id)
                    added.add(id)
                    break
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

print("Central value is {}".format(grid[grid_dim//2][grid_dim//2]))

