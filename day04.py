#!/usr/bin/env python3

import sys
import math
import copy

def get_min_instruction_length(barcode):
    for instruction_length in range(1,len(barcode)):
        valid = True
        for i in range(instruction_length):
            if not valid:
                break

            # check each subsequent character at position i to see if it matches (or, if initially ?, matches the first non-? character encountered)
            to_match = barcode[i]
            check_at = i + instruction_length
            while check_at < len(barcode):
                if to_match == "?":
                    to_match = copy.copy(barcode[check_at])
                    check_at += instruction_length
                elif barcode[check_at] == "?" or barcode[check_at] == to_match:
                    check_at += instruction_length
                else:
                    valid = False
                    break
        if valid:
            return instruction_length

    return len(barcode)

if len(sys.argv) != 2:
    print("Help: {} <filename>".format(sys.argv[0]))
    sys.exit(0)

barcodes = []
with open(sys.argv[1]) as file:
    for line in file:
        barcodes.append(list(line.strip()))

total_min_instructions = 0
for barcode in barcodes:
    total_min_instructions += get_min_instruction_length(barcode)
print("Total minimum instructions for individual barcodes: {}".format(total_min_instructions))

concatenated_barcode = [character for barcode in barcodes for character in barcode]
print("Total minimum instructions for concatenated barcode: {}".format(get_min_instruction_length(concatenated_barcode)))


