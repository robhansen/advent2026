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

old_results = set()
prev_results = {0}

while True:
    new_results = set()
    for input_val in prev_results:
        for operation in operations:
            result = perform_operation(input_val, operation)
            if len(str(result)) > 4: # ignore results of more than 4 digits
                continue
            if result not in old_results and result not in prev_results:
                new_results.add(result)
    if not new_results: # once we stop finding new results, we're done
        break
    old_results.update(prev_results)
    prev_results = new_results

print("The sum of unique results is {}".format(sum(old_results) + sum(prev_results)))

