#!/usr/bin/env python3

import sys
import re

NAME_TO_FIND = "CD"

class Location:
    def __init__(self, input):
        self.coords = None
        self.relative_to_ref = None
        self.between_refs = False
        self.referenced_by = set()
        match = re.fullmatch(r"(\S+) is at ([+-]?\d+),([+-]?\d+)", input)
        if match:
            self.name = match[1]
            self.coords = [int(match[2]), int(match[3])]
        else:
            match = re.fullmatch(r"(\S+) is ([+-]?\d+),([+-]?\d+) from (\S+)", input)
            if match:
                self.name = match[1]
                self.relative_to_ref = [int(match[2]), int(match[3])]
                self.references = [match[4]]
            else:
                match = re.fullmatch(r"(\S+) is between (\S+) and (\S+)", input)
                if match:
                    self.name = match[1]
                    self.between_refs = True
                    self.references = [match[2], match[3]]
                else:
                    raise ValueError("Invalid input format")

def assign_references(name, locations, known_locations):
    if locations[name].coords is None:
        for reference in locations[name].references:
            print("{} is referenced by {}".format(reference, name))
            locations[reference].referenced_by.add(name)
            assign_references(reference, locations, known_locations)
    else:
        known_locations.add(name)

if len(sys.argv) != 2:
    print("Help: {} <filename>".format(sys.argv[0]))
    sys.exit(0)

locations = {}
with open(sys.argv[1]) as file:
    for line in file:
        new_location = Location(line.strip())
        locations[new_location.name] = new_location

known_locations_with_unresolved_references = set()
assign_references(NAME_TO_FIND, locations, known_locations_with_unresolved_references)

# now work forward from the relevant known locations to locate the ones they are connected to
while True:
    known_locations_with_no_unresolved_references = set()
    new_known_locations_with_unresolved_references = set()
    for location in known_locations_with_unresolved_references:
        unresolved = False
        for reference in locations[location].referenced_by:
            if locations[reference].coords is not None:
                continue
            if locations[reference].relative_to_ref is not None:
                locations[reference].coords = [
                    locations[reference].relative_to_ref[0] + locations[location].coords[0],
                    locations[reference].relative_to_ref[1] + locations[location].coords[1]
                ]
                new_known_locations_with_unresolved_references.add(reference)
            else:
                 if locations[locations[reference].references[0]].coords is not None and locations[locations[reference].references[1]].coords is not None:
                     locations[reference].coords = [
                         (locations[locations[reference].references[0]].coords[0] + locations[locations[reference].references[1]].coords[0]) // 2,
                         (locations[locations[reference].references[0]].coords[1] + locations[locations[reference].references[1]].coords[1]) // 2
                     ]
                     new_known_locations_with_unresolved_references.add(reference)
                 else:
                     unresolved = True # can't resolve this reference until the other location's coordinates are known

        if not unresolved:
            known_locations_with_no_unresolved_references.add(location)

    for location in known_locations_with_no_unresolved_references:
        known_locations_with_unresolved_references.remove(location)
    for location in new_known_locations_with_unresolved_references:
        known_locations_with_unresolved_references.add(location)

    if locations[NAME_TO_FIND].coords is not None:
        print("{} coordinates: {}".format(NAME_TO_FIND, locations[NAME_TO_FIND].coords))
        break
        
    





