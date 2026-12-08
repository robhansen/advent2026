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

password_start = password_start + 100000000000000 # part 2 offset
print("Seed:", seed)
print("Password start:", password_start)
print("Password length:", password_length)

# work out number of iterations to generate a seed long enough to read the password portion
seed_len = len(seed)
iterations_required = 0
len_prior_to_last_iteration = 0
while seed_len < password_start + password_length: # could solve this algebraically but I am lazy
    iterations_required = iterations_required + 1
    len_prior_to_last_iteration = seed_len
    seed_len = seed_len + iterations_required

# generate enough of the seed to get to the point where we read off the final chunk that will be applied to the end before reading the password
i = 0
while len(seed) < (iterations_required + iterations_required + password_length):
    i = i+1
    copied = seed[i-1:(i-1)+i]
    seed = seed + copied[::-1]

# read the password from the final chunk itself
final_chunk = seed[iterations_required-1:(iterations_required)+iterations_required]
final_chunk = final_chunk[::-1] # reverse
print("Password is {}".format(final_chunk[(password_start-len_prior_to_last_iteration):(password_start-len_prior_to_last_iteration)+password_length]))
