#!/usr/bin/env python3

import sys
import re

def perform_operation(input, operation):
    match = re.fullmatch(r"\[(\d+)\]", operation)
    if match:
        if input==0:
            return int(match.group(1))
        else:
            return int(str(input) + match.group(1))

    match = re.fullmatch(r"\[\*(\d+)\]", operation)
    if match:
        return input*int(match.group(1))

    match = re.fullmatch(r"\[\/(\d+)\]", operation)
    if match:
        return input//int(match.group(1))

    match = re.fullmatch(r"\[(\d+)->(\d+)\]", operation)
    if match:
        return int("".join([match.group(2) if digit == match.group(1) else digit for digit in list(str(input))]))

    if operation == "[oct]":
        return int(oct(input)[2:])

    if operation == "[bksp]":
        if len(str(input)) == 1:
            return 0
        return int(str(input)[:-1])

    assert False, "Unsupported operation: {}".format(operation)

if len(sys.argv) != 2:
    print("Help: {} <filename>".format(sys.argv[0]))
    sys.exit(0)

with open(sys.argv[1]) as file:
    for line in file:
        operations = [x for x in line.strip().split()]

results = [{0}, set(), set(), set()] # after zero, one, two and three button presses

for i in range(1,4):
    for input_val in results[i-1]:
        for operation in operations:
            result = perform_operation(input_val, operation)
            print("Result after operation {} on {}: {}".format(operation, input_val, result))

            # if already present in a previous set of results, do not add it to the current set of results as it would be redundant as we only count each unique result once
            already_present = False
            for j in range(i):
                if result in results[j]:
                    already_present = True
                    break
            if not already_present:
                results[i].add(result)

print("The sum of unique results is {}".format(sum(results[1])+sum(results[2])+sum(results[3])))

