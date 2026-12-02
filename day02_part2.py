#!/usr/bin/env python3

import sys

if len(sys.argv) != 2:
    print("Help: {} <filename>".format(sys.argv[0]))
    sys.exit(0)

SEQUENCE = "roygbv"
def calculate_distance(chars, line):
    distance = 0
    previous_char = SEQUENCE[0]

    while any(chars[key] != 0 for key in chars):
        next_char_index = SEQUENCE.index(previous_char)
        while True:
            if SEQUENCE[next_char_index] in chars and chars[SEQUENCE[next_char_index]] > 0:
                distance_change = next_char_index - SEQUENCE.index(previous_char)
                if distance_change <= 0:
                    distance_change = 6-abs(distance_change)
                distance += distance_change

                chars[SEQUENCE[next_char_index]] -= 1
                previous_char = SEQUENCE[next_char_index]
                break
            else:
                next_char_index = (next_char_index - 1) % 6

    print("total distance for input {} is {}".format(line, distance))        

with open(sys.argv[1]) as file:
    for line in file:
        chars = {} # ordering no longer matters
        for char in line.strip():
            if char not in chars:
                chars[char] = 0
            chars[char] += 1

        calculate_distance(chars, line.strip())
