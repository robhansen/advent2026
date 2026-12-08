#!/usr/bin/env python3

import sys

if len(sys.argv) != 2:
    print("Help: {} <filename>".format(sys.argv[0]))
    sys.exit(0)

locations = {}
with open(sys.argv[1]) as file:
    seed = file.readline().strip().split()[-1]
    password_start = int(file.readline().strip().split()[-1])
    password_length = int(file.readline().strip().split()[-1])

print("Seed:", seed)
print("Password start:", password_start)
print("Password length:", password_length)

i = 0
while len(seed) < password_start + password_length:
    i = i+1
    copied = seed[i-1:(i-1)+i]
    seed = seed + copied[::-1]

print("Password is {}".format(seed[password_start-1:password_start-1+password_length]))
    