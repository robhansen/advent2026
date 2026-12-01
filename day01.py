#!/usr/bin/env python3

import sys

if len(sys.argv) != 2:
    print("Help: {} <filename>".format(sys.argv[0]))
    sys.exit(0)

ids = {}
with open(sys.argv[1]) as file:
    for line in file:
        id_val = int(line.strip())
        if id_val not in ids:
            ids[id_val] = 0
        ids[id_val] += 1

ids = sorted(ids.items(), key=lambda item: item[1], reverse=True)
print("The multiplication of the top three IDs is", ids[0][0] * ids[1][0] * ids[2][0])
print("The multiplication of the bottom three IDs is", ids[-1][0] * ids[-2][0] * ids[-3][0])
