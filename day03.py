#!/usr/bin/env python3

import sys

if len(sys.argv) != 2:
    print("Help: {} <filename>".format(sys.argv[0]))
    sys.exit(0)

trees = []
with open(sys.argv[1]) as file:
    for line in file:
        tree_row = [1 if x == '#' else 0 for x in line.strip()]
        trees.append(tree_row)

squares = 0
for window in range(1, min(len(trees), len(trees[0]))):
    for y in range(len(trees) - window):
        for x in range(len(trees[0]) - window):
            if (trees[y][x]+trees[y+window][x]+trees[y][x+window]+trees[y+window][x+window]==4):
                squares += 1

print("Total non-rotated squares in the forest:", squares)

rotated_squares = 0
for window in range(1, min(len(trees), len(trees[0]))):
    for y in range(len(trees) - window):
        for x in range(len(trees[0]) - window):
            for rotation_offset in range(window):
                if (trees[y][x+rotation_offset]+trees[y+window-rotation_offset][x]+trees[y+rotation_offset][x+window]+trees[y+window][x+window-rotation_offset]==4):
                    rotated_squares += 1

print("Total rotated squares in the forest:", rotated_squares)
