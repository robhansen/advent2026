#!/usr/bin/env python3

import sys

if len(sys.argv) != 2:
    print("Help: {} <filename>".format(sys.argv[0]))
    sys.exit(0)

SEQUENCE = "roygbv"
def calculate_distance(input_string):
    distance = 0
    index = 0
    for char in input_string:
        change = SEQUENCE.index(char) - index
        if change <= 0:
            change = 6-abs(change)
        distance += change
        index = SEQUENCE.index(char)
    print("total distance for input {} is {}".format(input_string, distance))        

with open(sys.argv[1]) as file:
    for line in file:
        calculate_distance(line.strip())
